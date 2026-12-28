"""Exercise the native installed tool against real local TLS recipients."""

import gzip
import importlib
import importlib.metadata
import json
import socket
import runpy
from pathlib import Path
import ssl
import subprocess
import threading
import traceback
import tracemalloc
import types
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

import pytest
from pydantic import ValidationError
from swarmauri_base.tools.ToolBase import ToolBase

from swarmauri_tool_contextdevsearch import ContextDevSearchTool

pytestmark = pytest.mark.i9n
KEY = "synthetic-context-'\\key"
RESULT = {
    "url": "https://example.com/doc",
    "title": "Example",
    "description": "A page",
    "highlights": ["Relevant passage"],
}


@pytest.fixture
def recipient(tmp_path, monkeypatch):
    cert, key = tmp_path / "cert.pem", tmp_path / "key.pem"
    subprocess.run(
        [
            "openssl",
            "req",
            "-x509",
            "-newkey",
            "rsa:2048",
            "-nodes",
            "-keyout",
            str(key),
            "-out",
            str(cert),
            "-days",
            "1",
            "-subj",
            "/CN=api.context.dev",
            "-addext",
            "subjectAltName=DNS:api.context.dev",
        ],
        check=True,
        capture_output=True,
    )
    seen = []
    state = {"status": 200, "payload": {"results": [RESULT]}}

    class Handler(BaseHTTPRequestHandler):
        def do_POST(self):
            seen.append(
                {
                    "host": self.headers["Host"],
                    "path": self.path,
                    "auth": self.headers["Authorization"],
                    "encoding": self.headers["Accept-Encoding"],
                    "body": json.loads(
                        self.rfile.read(int(self.headers["Content-Length"]))
                    ),
                }
            )
            if state.get("close_connection"):
                self.connection.shutdown(socket.SHUT_RDWR)
                self.connection.close()
                return
            self.send_response(state["status"])
            if state["status"] == 302:
                self.send_header(
                    "Location",
                    f"https://api.context.dev:{self.server.server_port}/leak",
                )
            body = state.get("raw", json.dumps(state["payload"]).encode())
            for name, value in state.get("headers", {}).items():
                self.send_header(name, value)
            self.end_headers()
            self.wfile.write(body)

        def do_GET(self):
            seen.append({"path": self.path, "method": "GET"})
            self.send_response(400)
            self.end_headers()

        def log_message(self, *args):
            pass

    server = ThreadingHTTPServer(("127.0.0.1", 0), Handler)
    context = ssl.SSLContext(ssl.PROTOCOL_TLS_SERVER)
    context.load_cert_chain(cert, key)
    server.socket = context.wrap_socket(server.socket, server_side=True)
    thread = threading.Thread(target=server.serve_forever, daemon=True)
    thread.start()
    resolve = socket.getaddrinfo

    def local_dns(host, port, *args, **kwargs):
        if host == "api.context.dev":
            return resolve("127.0.0.1", server.server_port, *args, **kwargs)
        return resolve(host, port, *args, **kwargs)

    monkeypatch.setattr(socket, "getaddrinfo", local_dns)
    monkeypatch.setenv("SSL_CERT_FILE", str(cert))
    for name in (
        "HTTP_PROXY",
        "HTTPS_PROXY",
        "ALL_PROXY",
        "http_proxy",
        "https_proxy",
        "all_proxy",
    ):
        monkeypatch.delenv(name, raising=False)
    yield state, seen
    server.shutdown()
    server.server_close()
    thread.join()


def test_native_call_registration_and_serialization(recipient):
    _, seen = recipient
    entry = next(
        item
        for item in importlib.metadata.entry_points(group="swarmauri.tools")
        if item.name == "ContextDevSearchTool"
    )
    tool = entry.load()(api_key=KEY)
    assert entry.load() is ContextDevSearchTool
    assert tool.name == tool.type == "ContextDevSearchTool"
    assert isinstance(tool, ToolBase)
    assert tool.resource == "Tool" and tool.type == "ContextDevSearchTool"
    assert {p.name for p in tool.parameters} == {"query", "limit"}
    assert tool.call(query="public retrieval", limit=1) == {
        "results": [RESULT]
    }
    assert seen == [
        {
            "host": "api.context.dev",
            "path": "/v1/search",
            "auth": f"Bearer {KEY}",
            "encoding": "gzip",
            "body": {
                "query": "public retrieval",
                "index": {"id": "web", "highlights": {}},
                "limit": 1,
            },
        }
    ]
    assert (
        KEY
        not in repr(tool)
        + tool.model_dump_json()
        + str(tool.model_dump())
        + tool.model_dump_yaml()
    )
    serialized = tool.model_dump()
    assert "api_key" not in serialized
    restored = ContextDevSearchTool(**serialized, api_key=KEY)
    assert restored.call(query="restored") == {"results": [RESULT]}


@pytest.mark.parametrize(
    "payload", [{"results": []}, {"results": [{**RESULT, "highlights": []}]}]
)
def test_empty_results_and_highlights_are_preserved(recipient, payload):
    state, _ = recipient
    state["payload"] = payload
    assert ContextDevSearchTool(api_key=KEY)(query="empty") == payload


@pytest.mark.parametrize("status", [302, 401, 429, 500])
def test_provider_failures_are_private_and_never_redirect(recipient, status):
    state, seen = recipient
    state.update(status=status, payload={"error": KEY + repr(KEY)})
    with pytest.raises(RuntimeError) as error:
        ContextDevSearchTool(api_key=KEY)(query="public")
    text = "".join(traceback.format_exception(error.value))
    assert KEY not in text and repr(KEY) not in text
    assert len(seen) == 1 and seen[0]["path"] == "/v1/search"
    assert error.value.__context__ is None


@pytest.mark.parametrize(
    "payload",
    [
        None,
        {},
        {"results": None},
        {"results": [{}]},
        {"results": [{**RESULT, "highlights": "bad"}]},
        {"results": [{**RESULT, "highlights": [4]}]},
        {"results": [{**RESULT, "url": "javascript:bad"}]},
    ],
)
def test_malformed_responses_fail_closed(recipient, payload):
    state, _ = recipient
    state["payload"] = payload
    with pytest.raises(RuntimeError, match="invalid response"):
        ContextDevSearchTool(api_key=KEY)(query="public")


def test_invalid_json_does_not_reflect_payload(recipient):
    state, _ = recipient
    state["raw"] = (KEY + repr(KEY)).encode()
    with pytest.raises(RuntimeError) as error:
        ContextDevSearchTool(api_key=KEY)(query="public")
    assert KEY not in "".join(traceback.format_exception(error.value))
    assert error.value.__context__ is None


@pytest.mark.parametrize(
    "arguments",
    [
        {"query": ""},
        {"query": "  "},
        {"query": 4},
        {"query": "x", "limit": 0},
        {"query": "x", "limit": 101},
        {"query": "x", "limit": True},
        {"query": "x", "limit": "3"},
    ],
)
def test_invalid_input_never_sends(recipient, arguments):
    _, seen = recipient
    with pytest.raises(ValueError):
        ContextDevSearchTool(api_key=KEY)(**arguments)
    assert not seen


def test_secret_validation_hides_inputs():
    with pytest.raises(ValidationError) as error:
        ContextDevSearchTool(api_key=KEY, parameters=KEY)
    assert KEY not in str(error.value) + repr(error.value)
    with pytest.raises(ValidationError):
        ContextDevSearchTool(api_key="")


@pytest.mark.parametrize(
    "url",
    [
        "http://:80",
        "http://user@",
        "http://exa mple.com",
        "https://example.com/a\tb",
        "https://example.com/\x7f",
        "http://exa\u2003mple.com",
    ],
)
def test_provider_url_requires_host_without_whitespace(recipient, url):
    state, seen = recipient
    state["payload"] = {"results": [{**RESULT, "url": url}]}
    with pytest.raises(RuntimeError, match="invalid response"):
        ContextDevSearchTool(api_key=KEY).call(query="public")
    assert len(seen) == 1


@pytest.mark.parametrize("limit", [1, 100])
def test_requested_boundary_and_over_return_are_bounded(recipient, limit):
    state, seen = recipient
    state["payload"] = {"results": [RESULT] * (limit + 1)}
    result = ContextDevSearchTool(api_key=KEY).call(
        query="public", limit=limit
    )
    assert len(result["results"]) == limit
    assert seen[0]["body"]["limit"] == limit


@pytest.mark.parametrize("encoding", [None, "gzip"])
@pytest.mark.parametrize("content_length", [True, False])
@pytest.mark.parametrize("extra_bytes", [0, 1])
def test_decoded_response_size_is_bounded(
    recipient, monkeypatch, encoding, content_length, extra_bytes
):
    module = importlib.import_module(ContextDevSearchTool.__module__)
    state, seen = recipient
    body = json.dumps({"results": [RESULT]}).encode()
    monkeypatch.setattr(module, "MAX_RESPONSE_BYTES", len(body))
    # A trailing space keeps the document valid JSON, only one byte longer.
    body += b" " * extra_bytes
    state["raw"] = gzip.compress(body) if encoding else body
    headers = {"Content-Encoding": encoding} if encoding else {}
    if content_length:
        headers["Content-Length"] = str(len(state["raw"]))
    state["headers"] = headers
    parsed = []
    loads = json.loads

    def recording_loads(data, *args, **kwargs):
        parsed.append(bytes(data))
        return loads(data, *args, **kwargs)

    tool = ContextDevSearchTool(api_key=KEY)
    monkeypatch.setattr(
        module, "json", types.SimpleNamespace(loads=recording_loads)
    )
    if not extra_bytes:
        assert tool(query="public") == {"results": [RESULT]}
        assert parsed == [body]
    else:
        with pytest.raises(RuntimeError, match="too large") as error:
            tool(query="public")
        text = "".join(traceback.format_exception(error.value))
        assert KEY not in text and RESULT["title"] not in str(error.value)
        assert error.value.__context__ is None
        assert parsed == []
    assert len(seen) == 1


def test_highly_compressed_response_is_not_expanded_in_memory(recipient):
    state, seen = recipient
    state["raw"] = gzip.compress(bytes(64 * 1024 * 1024))
    state["headers"] = {"Content-Encoding": "gzip"}
    assert len(state["raw"]) < 128 * 1024
    tool = ContextDevSearchTool(api_key=KEY)
    tracemalloc.start()
    try:
        with pytest.raises(RuntimeError, match="too large"):
            tool(query="public")
        peak = tracemalloc.get_traced_memory()[1]
    finally:
        tracemalloc.stop()
    assert peak < 16 * 1024 * 1024
    assert seen[0]["encoding"] == "gzip"


@pytest.mark.parametrize(
    ("encoding", "raw"),
    [
        ("gzip", b"not gzip"),
        ("br", b"{}"),
        ("gzip", gzip.compress(b'{"results": []}')[:-1]),
        ("gzip", gzip.compress(b'{"results": []}') + gzip.compress(b" ")),
    ],
)
def test_undecodable_response_has_private_error(recipient, encoding, raw):
    state, _ = recipient
    state["raw"] = raw
    state["headers"] = {"Content-Encoding": encoding}
    with pytest.raises(RuntimeError, match="request failed") as error:
        ContextDevSearchTool(api_key=KEY)(query="public")
    assert error.value.__context__ is None


def test_closed_connection_has_private_error(recipient):
    state, seen = recipient
    state["close_connection"] = True
    with pytest.raises(RuntimeError, match="request failed") as error:
        ContextDevSearchTool(api_key=KEY).call(query="public")
    text = "".join(traceback.format_exception(error.value))
    assert KEY not in text and repr(KEY) not in text
    assert error.value.__context__ is None
    assert len(seen) == 1


@pytest.mark.parametrize(
    "policy_field, expected_wire",
    [("guard", 0), ("guardrails", 0), ("output_guardrails", 1)],
)
def test_documented_restore_retains_explicit_policy(
    recipient, monkeypatch, policy_field, expected_wire
):
    from swarmauri_core.guards import IGuard
    from swarmauri_core.guardrails import IGuardrail
    from swarmauri_standard.records.guardrails import GuardrailResult
    import swarmauri_tool_contextdevsearch

    class DenyGuard(IGuard):
        def evaluate(self, context):
            return GuardrailResult(False, "synthetic policy denial")

        def enforce(self, context):
            raise PermissionError("synthetic policy denial")

        async def aevaluate(self, context):
            return self.evaluate(context)

        async def aenforce(self, context):
            self.enforce(context)

    class DenyRail(IGuardrail):
        def evaluate(self, context):
            return GuardrailResult(False, "synthetic policy denial")

    _, seen = recipient
    created = []
    policy = DenyGuard() if policy_field == "guard" else (DenyRail(),)

    def with_original_policy(*args, **kwargs):
        if not created:
            kwargs[policy_field] = policy
        tool = ContextDevSearchTool(*args, **kwargs)
        created.append(tool)
        return tool

    monkeypatch.setattr(
        swarmauri_tool_contextdevsearch,
        "ContextDevSearchTool",
        with_original_policy,
    )
    monkeypatch.setenv("CONTEXT_DEV_API_KEY", KEY)
    example = Path(__file__).resolve().parents[2] / "docs/readme/usage.py"
    with pytest.raises(PermissionError, match="synthetic policy denial"):
        runpy.run_path(str(example))
    assert len(seen) == expected_wire
    assert len(created) == 2
    assert getattr(created[1], policy_field) == getattr(
        created[0], policy_field
    )


@pytest.mark.parametrize(
    "url",
    [
        "https://example.com:bad/",
        "https://example.com:65536/",
        "https://example.com:99999/",
        "https://example.com:-1/",
    ],
)
def test_provider_url_requires_valid_port(recipient, url):
    state, seen = recipient
    state["payload"] = {"results": [{**RESULT, "url": url}]}
    with pytest.raises(RuntimeError, match="invalid response") as error:
        ContextDevSearchTool(api_key=KEY).call(query="public")
    assert error.value.__cause__ is None
    assert error.value.__context__ is None
    assert len(seen) == 1


@pytest.mark.parametrize("port", [0, 1, 65535])
def test_provider_url_preserves_valid_port_boundaries(recipient, port):
    state, seen = recipient
    result = {**RESULT, "url": f"https://example.com:{port}/"}
    state["payload"] = {"results": [result]}
    assert ContextDevSearchTool(api_key=KEY).call(query="public") == {
        "results": [result]
    }
    assert len(seen) == 1
