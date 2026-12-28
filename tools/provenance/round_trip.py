"""Sign a build, save its evidence to a mock pod, and verify it offline."""

import asyncio
from importlib.metadata import entry_points

import httpx
from cryptography.hazmat.primitives.asymmetric.ed25519 import Ed25519PrivateKey
from swarmauri.interface_registry import InterfaceRegistry
from swarmauri_base.crypto.enums import ExportPolicy, KeyType, KeyUse
from swarmauri_standard.records.crypto import CryptoKeyRef as KeyRef
from swarmauri_standard.records.provenance import Artifact, VerificationPolicy
from swarmauri_provenance_slsa import SlsaProvenance
from swarmauri_provenance_solid import SolidProvenance
from swarmauri_tool_inspectcontent import InspectContentTool
from swarmauri_tool_signcontent import SignContentTool
from swarmauri_tool_verifycontent import VerifyContentTool


async def main():
    base = InterfaceRegistry.get_interface_for_resource("swarmauri.provenance")
    providers = {
        ep.name
        for ep in entry_points(group="swarmauri.provenance")
        if issubclass(ep.load(), base)
    }
    assert {
        "C2paProvenance",
        "InTotoProvenance",
        "JwsProvenance",
        "SlsaProvenance",
        "VcProvenance",
        "SolidProvenance",
        "W3cProvenance",
    } <= providers
    print("Discovered", sorted(providers))
    params = {"source": "https://example.org/project", "ref": "refs/tags/v1"}
    provider = SolidProvenance(
        provider=SlsaProvenance(
            builder_id="https://ci.example/worker",
            build_type="https://build.example/v1",
            expected_parameters=params,
        )
    )
    private = Ed25519PrivateKey.generate()
    key = KeyRef(
        "build",
        1,
        KeyType.ED25519,
        (KeyUse.SIGN,),
        ExportPolicy.NONE,
        material=private.private_bytes_raw(),
    )
    policy = VerificationPolicy(trusted_keys=(private.public_key().public_bytes_raw(),))
    artifact = Artifact(b"build output", "application/octet-stream", "output.bin")
    pending = {}

    def store(signed):
        pending["build"] = signed
        return "build"

    result = await SignContentTool(
        provider=provider,
        artifact=artifact,
        claims=params,
        resolve_key=lambda: key,
        store=store,
    ).asign()
    resources = {}

    def pod(request):
        if request.method == "PUT":
            assert request.headers["If-None-Match"] == "*"
            resources[request.url] = request.content
            return httpx.Response(201)
        return httpx.Response(200, content=resources[request.url])

    container = "https://pod.example/builds/"
    async with httpx.AsyncClient(transport=httpx.MockTransport(pod)) as client:
        digest = await provider.publish(client, container, pending[result["reference"]])
        evidence = await provider.fetch(client, container, digest)
    inspection = await InspectContentTool(
        provider=provider, artifact=artifact, evidence=evidence
    ).ainspect()
    assert inspection["status"] == "unverified"
    verified = await VerifyContentTool(
        provider=provider, artifact=artifact, evidence=evidence, policy=policy
    ).averify()
    assert verified["trusted"], verified
    print("Build evidence", verified["status"])


if __name__ == "__main__":
    asyncio.run(main())
