"""Run the five-process HTTPS example described in invocations.md."""

import argparse
import asyncio
import json
import os
import ssl
import sys
import time
import socket
import subprocess
from contextlib import AsyncExitStack, asynccontextmanager
from pathlib import Path
from tempfile import TemporaryDirectory
from types import SimpleNamespace
from uuid import uuid4
from cryptography import x509
from cryptography.hazmat.primitives import hashes, serialization as ser
from cryptography.hazmat.primitives.asymmetric import ec

from swarmauri_toolllm_default.ToolLLM import ToolLLM
from swarmauri_inference_chatcompletions import ChatCompletionsClient
from swarmauri_llm_llamacpp import LlamaCppInferenceServer, LlamaCppModel
from swarmauri_schemaconverter_chatcompletions import (
    ChatCompletionsSchemaConverter,
)
from swarmauri_certs_x509 import X509CertService
from swarmauri_base.crypto.enums import ExportPolicy, KeyType, KeyUse
from swarmauri_base.crypto import CryptoKeyRef


from swarmauri_toolkit_default.Toolkit import Toolkit
from swarmauri_agent_tool.ToolAgent import ToolAgent
from swarmauri_conversation_default.Conversation import Conversation
from swarmauri_base.invocations import (
    EdgeAuthorizationBinding,
    InvocationContext,
    InvocationRequest,
)
from swarmauri_base.permissions import Permission
from swarmauri_workflow_documentassistant.composition import create_runtime
from swarmauri_keyprovider_local import LocalKeyProvider
from swarmauri_base.key_providers import KeySpec
from swarmauri_base.key_providers.enums import KeyAlg, KeyClass
from swarmauri_tokens_jwt import JWTTokenService
from swarmauri_workflow_documentassistant.tools import AuthorizedDocumentTool

from swarmauri_invoker_default import DefaultInvoker
from swarmauri_invoker_delegated import DelegatedInvoker
from swarmauri_invocationendpoint_default import InvocationEndpoint
from swarmauri_authoritystrategy_broker import (
    BrokerAuthorityStrategy,
    DelegationBroker,
    BrokerVerifier,
)
from swarmauri_transport_asgi import ASGITransport
from swarmauri_base.transports.http_errors import HttpRequestError
from swarmauri_permission_explicit import ExplicitPermissionPolicy
from swarmauri_serviceregistry_default import ServiceRegistry
from swarmauri_runstore_sqlite import SqliteRunStore
from swarmauri_transport_httpx.HttpxClient import HttpxClient

MODEL = os.environ.get("QWEN_GGUF", "Qwen3-1.7B-Q8_0.gguf")
SERVER = os.environ.get("LLAMA_SERVER", "llama-server")
HOST = "127.0.0.1"
BOTH = tuple(
    Permission("documents:read", r, "acme") for r in ("doc:123", "doc:456")
)
EDGES = {
    k: EdgeAuthorizationBinding(k, a, b, "read", BOTH)
    for k, a, b in [
        ("review", "editor", "reviewer"),
        ("fetch", "reviewer", "documents"),
    ]
}
ROLES = ["broker", "editor", "reviewer", "documents", "model"]

KEY_PASSWORDS = {}


async def identities(folder):
    import secrets

    KEY_PASSWORDS.update(
        {role: secrets.token_hex(32) for role in ROLES if role != "model"}
    )
    service = X509CertService()

    async def issue(role, ca=None):
        key = ec.generate_private_key(ec.SECP256R1())
        pem = key.private_bytes(
            ser.Encoding.PEM, ser.PrivateFormat.PKCS8, ser.NoEncryption()
        )
        ref = CryptoKeyRef(
            kid=role,
            version=1,
            key_type=KeyType.EC,
            uses=(KeyUse.SIGN,),
            export_policy=ExportPolicy.SECRET_WHEN_ALLOWED,
            material=pem,
            public=None,
            tags={},
        )
        bounds = dict(
            not_before=int(time.time()) - 120,
            not_after=int(time.time()) + 1800,
        )
        if ca:
            csr = await service.create_csr(
                ref,
                {"CN": role},
                san={
                    "dns": [role + ".demo.test"],
                    "uri": ["spiffe://demo.test/" + role],
                },
            )
            cert = await service.sign_cert(
                csr,
                ca[0],
                ca_cert=ca[1],
                extensions={
                    "basic_constraints": {"ca": False},
                    "extended_key_usage": {
                        "oids": ["clientAuth", "serverAuth"]
                    },
                },
                **bounds,
            )
        else:
            cert = await service.create_self_signed(
                ref,
                {"CN": role},
                extensions={"basic_constraints": {"ca": True, "path_len": 0}},
                **bounds,
            )
        crt = x509.load_pem_x509_certificate(cert)
        (folder / (role + ".crt")).write_bytes(
            crt.public_bytes(ser.Encoding.PEM)
        )
        if ca:
            (folder / (role + ".key")).write_bytes(
                key.private_bytes(
                    ser.Encoding.PEM,
                    ser.PrivateFormat.PKCS8,
                    ser.BestAvailableEncryption(KEY_PASSWORDS[role].encode())
                    if role in KEY_PASSWORDS
                    else ser.NoEncryption(),
                )
            )
            print(
                role,
                "cert SHA256",
                crt.fingerprint(hashes.SHA256()).hex()[:16],
            )
        return ref, cert

    ca = await issue("demo-ca")
    for role in ROLES:
        await issue(role, ca)


def tls(folder, role, server=False):
    ctx = ssl.SSLContext(
        ssl.PROTOCOL_TLS_SERVER if server else ssl.PROTOCOL_TLS_CLIENT
    )
    ctx.minimum_version = ssl.TLSVersion.TLSv1_2
    ctx.load_verify_locations(str(folder / "demo-ca.crt"))
    ctx.verify_mode = ssl.CERT_REQUIRED
    if role:
        ctx.load_cert_chain(
            str(folder / (role + ".crt")),
            str(folder / (role + ".key")),
            password=KEY_PASSWORDS[role],
        )
    return ctx


def client(folder, role, target, url, record=None):
    async def identify(req):
        req.extensions["sni_hostname"] = target + ".demo.test"

    return HttpxClient(
        base_url=url,
        client_options=dict(
            verify=tls(folder, role),
            trust_env=False,
            timeout=100,
            event_hooks={
                "request": [identify],
                "response": [record] if record else [],
            },
        ),
    )


@asynccontextmanager
async def serve(folder, role, handler):
    async def app(scope, receive, send):
        meta = scope["extensions"]["swarmauri.tls"]
        cert = meta["verified_peer"]
        names = dict(cert["subjectAltName"]) if cert else {}
        peer = names.get("DNS", "").removesuffix(".demo.test")
        try:
            if (
                peer not in ROLES
                or names.get("URI") != "spiffe://demo.test/" + peer
            ):
                raise PermissionError("Unknown certificate")
            if scope["method"] != "POST":
                raise PermissionError("POST required")
            body = bytearray()
            while True:
                event = await receive()
                if event["type"] == "http.disconnect":
                    return
                body.extend(event.get("body", b""))
                if len(body) > 1048576:
                    raise PermissionError("Request too large")
                if not event.get("more_body"):
                    break
            headers = {k.decode(): v.decode() for k, v in scope["headers"]}
            status, result = await handler(
                peer, scope["path"], headers, bytes(body)
            )
        except PermissionError as exc:
            status, result = 403, {"error": str(exc)}
        print(role, meta["version"], peer, scope["path"], status, flush=True)
        await send(
            {
                "type": "http.response.start",
                "status": status,
                "headers": [(b"content-type", b"application/json")],
            }
        )
        await send(
            {
                "type": "http.response.body",
                "body": result
                if isinstance(result, bytes)
                else json.dumps(result).encode(),
            }
        )

    transport = ASGITransport(app)
    async with transport.server(
        host=HOST, port=0, ssl_ctx=tls(folder, role, True), lifespan="off"
    ):
        print(role, "ASGITransport", transport.bound_port)
        yield f"https://{HOST}:{transport.bound_port}"


@asynccontextmanager
async def inference(folder):
    with socket.socket() as sock:
        sock.bind((HOST, 0))
        port = sock.getsockname()[1]
    url = f"https://{HOST}:{port}"
    async with client(folder, None, "model", url) as probe:
        async with LlamaCppInferenceServer(
            executable=SERVER,
            model_path=MODEL,
            model_alias="qwen3",
            host=HOST,
            port=port,
            gpu_layers=99,
            probe=probe,
            tls_key=folder / "model.key",
            tls_cert=folder / "model.crt",
            api_key_file=folder / "model.keys",
            log_path=folder / "server.log",
        ) as server:
            print("Qwen3-1.7B", server.pid, server.endpoint)
            yield server.endpoint


async def worker(role, folder, stack):
    print(role, "PID", os.getpid())
    config = json.loads(input())
    KEY_PASSWORDS[role] = config.pop("password")
    task = SimpleNamespace(**config["task"])
    broker = await stack.enter_async_context(
        client(folder, role, "broker", config["broker"])
    )
    checks = BrokerVerifier(broker)
    reads = []
    sent = []

    async def capture(resp):
        print(role, "POST", resp.request.url, resp.status_code)
        if resp.status_code == 200:
            sent.append(resp.request)

    if role != "documents":
        model = await stack.enter_async_context(
            client(folder, role, "model", config["model"])
        )
        model.default_headers["Authorization"] = "Bearer " + config["api_key"]
        llama = LlamaCppModel(
            name="qwen3",
            allowed_models=["qwen3"],
            inference=ChatCompletionsClient(model),
        )
        print(role, type(llama).__name__, llama.name)
        edge = EDGES["review" if role == "editor" else "fetch"]
        wire = await stack.enter_async_context(
            client(folder, role, edge.service, config["next"], capture)
        )
        registry = ServiceRegistry()
        # The URL selects TLS for the HTTP transport.
        if not config["next"].startswith("https://"):
            raise ValueError("HTTPS required")
        registry.register_service(
            edge.service,
            dict(
                subject=edge.service,
                audience=edge.service,
                endpoint=config["next"] + "/invocations",
                protocol="http",
            ),
        )
        invoker = DefaultInvoker(
            services=registry,
            policy=ExplicitPermissionPolicy(),
            edges={edge.edge_id: edge},
            authorities={edge.edge_id: BrokerAuthorityStrategy(client=broker)},
            http_client=wire,
            timeout=90,
        )

        # Both paths enforce the same checks. The editor also requires
        # delegation if its route is ever reconfigured.
        if role == "editor":
            invoker = DelegatedInvoker(backend=invoker)
        print(role, type(invoker).__name__, type(wire).__name__)

        def build(context):
            async def dispatch(resource):
                print(role, "ReadDocument", resource)
                req = InvocationRequest(
                    str(uuid4()),
                    edge.edge_id,
                    task.task_id,
                    "read",
                    Permission("documents:read", resource, "acme"),
                    {"resource": resource},
                )
                return (await invoker.invoke(req, context)).value

            return ToolAgent(
                name=role,
                conversation=Conversation(),
                llm=ToolLLM(
                    name=llama.name,
                    allowed_models=llama.allowed_models,
                    inference=llama,
                    schema_converter=ChatCompletionsSchemaConverter(),
                    temperature=0,
                    max_tool_calls=1,
                    tool_choice="required",
                    max_tokens=256,
                    system_prompt=(
                        f"You are the {role}. The user supplies a "
                        "document ID. "
                        "Call ReadDocument once with that exact ID. After the "
                        "call summarize the result in one sentence, starting "
                        "with the product name. Preserve the "
                        "quarter, direction "
                        "and exact percentage."
                    ),
                ),
                toolkit=Toolkit(
                    tools={
                        "ReadDocument": AuthorizedDocumentTool(
                            callback=dispatch
                        )
                    }
                ),
            )

    if role == "editor":
        actor = build(InvocationContext(role, task.task_id, config["root"]))
        answer = await actor.aexec("doc:123")
        print("Editor answer", answer)
        assert all(
            s in answer.lower() for s in ("atlas", "12%", "q3", "increas")
        )
        try:
            await build(InvocationContext(role, task.task_id, None)).aexec(
                "doc:123"
            )
        except PermissionError as exc:
            assert "task grant" in str(exc)
            print("No grant denied:", exc)
        else:
            raise AssertionError("Missing grant accepted")
        async with client(
            folder, role, "documents", config["documents"]
        ) as wrong:
            r = await wrong.arequest(
                "POST",
                "/invocations",
                body=sent[0].content,
                headers={
                    "X-Forwarded-Client-Cert": "reviewer",
                    "Authorization": sent[0].headers["authorization"],
                },
            )
            assert (
                r.status_code == 403
                and r.json()["error"] == "Wrong mTLS caller"
            )
            print("Editor certificate on reviewer-only route: 403")
        return

    incoming = EDGES["review" if role == "reviewer" else "fetch"]
    actors = []

    async def handle(req, ctx):
        if role == "documents":
            resource = req.permission.target
            reads.append(resource)
            return (
                folder
                / {"doc:123": "brief.txt", "doc:456": "private.txt"}[resource]
            ).read_text()
        agent = build(ctx)
        actors.append(agent)
        summary = await agent.aexec(req.permission.target)
        print("Reviewer answer", summary)
        return summary

    endpoint = InvocationEndpoint(
        service=role,
        audience=role,
        edges={incoming.edge_id: incoming},
        tokens=checks,
        issuer=config["issuer"],
        tasks=SimpleNamespace(
            load=lambda key: task if key == task.task_id else None
        ),
        policy=ExplicitPermissionPolicy(),
        checkpoints=SqliteRunStore(path=folder / (role + ".db")),
        handler=handle,
        delegations=checks,
    )

    async def receive(peer, path, headers, body):
        if peer != incoming.caller:
            raise PermissionError("Wrong mTLS caller")
        status, _, data = await endpoint("POST", path, headers, body)
        return status, data

    url = await stack.enter_async_context(serve(folder, role, receive))
    (folder / (role + ".url")).write_text(url)
    print(role, url)
    while True:
        cmd = await asyncio.to_thread(input)
        if cmd == "stop":
            if role == "documents":
                assert reads == ["doc:123"]
                print("Verified reads", reads)
            return
        if cmd == "denied":
            try:
                actors[0].conversation = Conversation()
                await actors[0].aexec("doc:456")
            except PermissionError as exc:
                assert "Broker denied request" in str(exc)
                print("Reviewer doc:456 denied:", exc)
            else:
                raise AssertionError("Scope expansion")
        elif cmd == "replay":
            (original,) = sent
            r = await wire.arequest(
                "POST",
                str(original.url),
                body=original.content,
                headers={
                    "Authorization": original.headers["authorization"],
                    "Content-Type": "application/json",
                },
            )
            assert r.status_code == 403
            print("Same JWT and reviewer certificate after revocation: 403")
        (folder / cmd).touch()


async def supervisor(folder, stack):
    import secrets

    from importlib.metadata import version

    for package in (
        "swarmauri_authoritystrategy_delegated",
        "swarmauri_authoritystrategy_workload",
        "swarmauri_authoritystrategy_broker",
        "swarmauri_invocationendpoint_default",
        "swarmauri_inference_chatcompletions",
        "swarmauri_conversation_default",
        "swarmauri_toolkit_default",
        "swarmauri_schemaconverter_tool",
        "swarmauri_schemaconverter_chatcompletions",
        "swarmauri_llm_llamacpp",
        "swarmauri_invoker_default",
        "swarmauri_invoker_delegated",
        "swarmauri_transport_asgi",
        "swarmauri_transport_httpx",
    ):
        print(package, version(package))
    print("broker PID", os.getpid())
    await identities(folder)
    keys = {r: secrets.token_hex(32) for r in ("editor", "reviewer")}
    (folder / "model.keys").write_text("\n".join(keys.values()) + "\n")
    (folder / "brief.txt").write_text(
        "Product name: Atlas. Q3 revenue increased by 12% "
        "compared to the previous quarter.\nSource: demo data."
    )
    (folder / "private.txt").write_text("Internal draft.")
    signing_keys = LocalKeyProvider()
    ref = await signing_keys.create_key(
        KeySpec(
            klass=KeyClass.asymmetric,
            alg=KeyAlg.RSA_PSS_SHA256,
            uses=(KeyUse.SIGN, KeyUse.VERIFY),
            export_policy=ExportPolicy.SECRET_WHEN_ALLOWED,
            size_bits=2048,
        )
    )
    issuer = "https://reference.local"
    tokens = JWTTokenService(signing_keys, default_issuer=issuer)
    kid = ref.kid
    runtime = create_runtime(
        folder,
        tokens=tokens,
        kid=kid,
        issuer=issuer,
        edges=EDGES,
        recipients={"reviewer": "reviewer", "documents": "documents"},
    )
    task = runtime.manager.start("alice", "acme", BOTH, int(time.time()) + 600)
    root = runtime.delegations.root(task.task_id, "editor", BOTH, 2)
    chain = [root]
    print(
        "editor scope",
        [p.target for p in root.permissions],
        "depth",
        root.remaining_depth,
    )

    issuer_service = DelegationBroker(
        EDGES,
        {"reviewer": "reviewer", "documents": "documents"},
        runtime.delegations,
        tokens,
        issuer,
    )

    async def authority(peer, path, headers, body):
        status, data = await issuer_service.handle(peer, path, body)
        if path == "/issue" and status == 200:
            grant = await runtime.delegations.verify(
                data["token"], data["audience"], BOTH[0]
            )
            assert (
                grant.parent_id == chain[-1].grant_id
                and grant.holder == data["audience"]
            )
            assert [p.target for p in grant.permissions] == ["doc:123"]
            chain.append(grant)
            print(
                grant.holder,
                "scope",
                [p.target for p in grant.permissions],
                "depth",
                grant.remaining_depth,
            )
        return status, data

    broker = await stack.enter_async_context(
        serve(folder, "broker", authority)
    )
    model = await stack.enter_async_context(inference(folder))
    (folder / "model.keys").unlink()
    (folder / "model.key").unlink()
    cfg = dict(
        broker=broker,
        model=model,
        issuer=issuer,
        task=dict(
            task_id=task.task_id,
            status=task.status,
            expires_at=task.expires_at,
            tenant=task.tenant,
        ),
    )
    jobs = {}

    async def start(role, **extra):
        p = await asyncio.create_subprocess_exec(
            sys.executable,
            "-I",
            "-u",
            "-m",
            __package__,
            "--worker",
            role,
            str(folder),
            stdin=asyncio.subprocess.PIPE,
            creationflags=getattr(subprocess, "CREATE_NO_WINDOW", 0),
        )
        jobs[role] = p

        async def cleanup():
            if p.returncode is None:
                p.terminate()
                await p.wait()

        stack.push_async_callback(cleanup)
        p.stdin.write(
            (
                json.dumps(
                    dict(
                        cfg,
                        password=KEY_PASSWORDS.pop(role),
                        api_key=keys.get(role),
                        **extra,
                    )
                )
                + "\n"
            ).encode()
        )
        await p.stdin.drain()

    async def waitfile(role, name):
        for _ in range(1200):
            if jobs[role].returncode is not None:
                raise RuntimeError(role + " stopped early")
            if (folder / name).exists() and (
                (folder / name).stat().st_size or "." not in name
            ):
                return (folder / name).read_text()
            await asyncio.sleep(0.1)
        raise TimeoutError(name)

    async def command(role, cmd):
        p = jobs[role]
        p.stdin.write((cmd + "\n").encode())
        await p.stdin.drain()
        if cmd != "stop":
            await waitfile(role, cmd)

    async def finish(role):
        if await asyncio.wait_for(jobs[role].wait(), 120) != 0:
            raise RuntimeError(role + " failed")

    await start("documents")
    docs = await waitfile("documents", "documents.url")
    async with client(folder, None, "documents", docs) as anon:
        try:
            await anon.arequest("POST", "/invocations", json={})
        except HttpRequestError as exc:
            print(
                "No client certificate: TLS connection rejected",
                type(exc).__name__,
            )
        else:
            raise AssertionError("mTLS missing")
    await start("reviewer", next=docs)
    reviewer = await waitfile("reviewer", "reviewer.url")
    await start("editor", next=reviewer, documents=docs, root=root.grant_id)
    await finish("editor")
    assert len(set(p.pid for p in jobs.values())) == 3
    assert [g.remaining_depth for g in chain] == [2, 1, 0]
    await command("reviewer", "denied")
    runtime.delegations.revoke(root.grant_id)
    print("Root revoked")
    await command("reviewer", "replay")
    for role in ("reviewer", "documents"):
        await command(role, "stop")
        await finish(role)
    print(
        "PASS: independent workload certificates, process "
        "separation, scope, ancestry and revocation"
    )


async def main(worker_args):
    if not __debug__:
        raise RuntimeError("Run with assertions enabled")
    async with AsyncExitStack() as stack:
        if worker_args:
            await worker(worker_args[0], Path(worker_args[1]), stack)
        else:
            td = stack.enter_context(TemporaryDirectory())
            await supervisor(Path(td), stack)


def cli():
    parser = argparse.ArgumentParser(
        description=(
            "Run the delegated HTTPS demo. Set QWEN_GGUF to a local model "
            "and LLAMA_SERVER to the TLS-enabled llama-server binary."
        ),
    )
    parser.add_argument("--worker", nargs=2, help=argparse.SUPPRESS)
    args = parser.parse_args()
    if not Path(MODEL).is_file():
        parser.error("Set QWEN_GGUF to the Qwen GGUF path")
    asyncio.run(main(args.worker))
