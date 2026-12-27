import json
import socket

import httpx
import pytest

from swarmauri_standard.tools.JSONRequestsTool import JSONRequestsTool as Tool


def _mock_httpbin(request: httpx.Request) -> httpx.Response:
    data = {
        "args": dict(request.url.params),
        "headers": dict(request.headers),
        "origin": "0.0.0.0",
        "url": str(request.url),
    }
    if request.method in {"POST", "PUT", "DELETE"}:
        if request.content:
            try:
                data["json"] = json.loads(request.content.decode())
            except json.JSONDecodeError:
                data["json"] = None
        else:
            data["json"] = None
    return httpx.Response(200, json=data)


@pytest.fixture
def public_dns(monkeypatch):
    def resolve(host, port, **kwargs):
        assert host == "example.com"
        assert kwargs["type"] == socket.SOCK_STREAM
        return [
            (
                socket.AF_INET,
                socket.SOCK_STREAM,
                socket.IPPROTO_TCP,
                "",
                ("93.184.216.34", port),
            )
        ]

    monkeypatch.setattr(
        "swarmauri_standard.tools.JSONRequestsTool.socket.getaddrinfo",
        resolve,
    )


@pytest.fixture
def tool(public_dns):
    transport = httpx.MockTransport(_mock_httpbin)
    client = httpx.Client(transport=transport)
    return Tool(
        client=client,
        allowed_origins={"https://example.com"},
        allowed_methods={"get", "post", "put", "delete"},
        allowed_headers={"accept", "content-type"},
    )


@pytest.mark.unit
def test_ubc_resource():
    tool = Tool()
    assert tool.resource == "Tool"


@pytest.mark.unit
def test_ubc_type():
    assert Tool().type == "JSONRequestsTool"


@pytest.mark.unit
def test_initialization():
    tool = Tool()
    assert type(tool.id) is str


@pytest.mark.unit
def test_serialization():
    tool = Tool(
        allowed_origins={"https://example.com"},
        allowed_methods={"get", "post"},
        allowed_headers={"accept", "authorization"},
    )
    restored = Tool.model_validate_json(tool.model_dump_json())

    assert restored.id == tool.id
    assert restored.allowed_origins == tool.allowed_origins
    assert restored.allowed_methods == tool.allowed_methods
    assert restored.allowed_headers == tool.allowed_headers


@pytest.mark.parametrize(
    "method, url, kwargs",
    [
        ("get", "https://example.com/get", {}),
        ("post", "https://example.com/post", {"json": {"key": "value"}}),
        ("put", "https://example.com/put", {"json": {"key": "value"}}),
        ("delete", "https://example.com/delete", {}),
    ],
)
@pytest.mark.unit
def test_call(method, url, kwargs, tool):
    expected_keys = {"args", "headers", "origin", "url"}

    result = tool(method, url, **kwargs)

    assert isinstance(result, dict), (
        f"Expected dict, but got {type(result).__name__}"
    )
    assert expected_keys.issubset(result.keys()), (
        f"Expected keys {expected_keys} to be a subset of {result.keys()}"
    )

    if method in ["post", "put", "delete"]:
        assert "json" in result, (
            f"Expected 'json' key for {method.upper()} method"
        )
        if kwargs.get("json"):
            assert result["json"] == kwargs["json"], (
                f"Expected JSON payload {kwargs['json']}, but got "
                f"{result['json']}"
            )

    assert result["url"] == url, f"Expected URL {url}, but got {result['url']}"


@pytest.mark.unit
def test_requires_explicit_allowed_origin():
    client = httpx.Client(
        transport=httpx.MockTransport(
            lambda _request: pytest.fail("blocked destination was requested")
        )
    )
    tool = Tool(client=client)

    with pytest.raises(ValueError, match="configured allowed origins"):
        tool("get", "http://127.0.0.1/latest/meta-data")


@pytest.mark.unit
def test_requires_an_exact_allowed_origin():
    client = httpx.Client(
        transport=httpx.MockTransport(
            lambda _request: pytest.fail("unapproved origin was requested")
        )
    )
    tool = Tool(client=client, allowed_origins={"https://example.com"})

    with pytest.raises(ValueError, match="configured allowed origins"):
        tool("get", "https://example.com.attacker.invalid/data")


@pytest.mark.parametrize(
    "address",
    [
        "127.0.0.1",
        "10.0.0.1",
        "169.254.169.254",
        "::1",
        "::ffff:127.0.0.1",
        "fd00::1",
    ],
)
@pytest.mark.unit
def test_rejects_nonpublic_resolved_addresses(address, monkeypatch):
    family = socket.AF_INET6 if ":" in address else socket.AF_INET
    socket_address = (
        (address, 443, 0, 0) if family == socket.AF_INET6 else (address, 443)
    )

    def resolve(host, port, **kwargs):
        assert host == "service.example"
        assert port == 443
        assert kwargs["type"] == socket.SOCK_STREAM
        return [
            (
                socket.AF_INET,
                socket.SOCK_STREAM,
                socket.IPPROTO_TCP,
                "",
                ("93.184.216.34", port),
            ),
            (
                family,
                socket.SOCK_STREAM,
                socket.IPPROTO_TCP,
                "",
                socket_address,
            ),
        ]

    monkeypatch.setattr(
        "swarmauri_standard.tools.JSONRequestsTool.socket.getaddrinfo",
        resolve,
    )
    client = httpx.Client(
        transport=httpx.MockTransport(
            lambda _request: pytest.fail(
                "non-public destination was requested"
            )
        )
    )
    tool = Tool(client=client, allowed_origins={"https://service.example"})

    with pytest.raises(ValueError, match="public IP addresses"):
        tool("get", "https://service.example/data")


@pytest.mark.unit
def test_restricts_methods_and_headers(public_dns):
    client = httpx.Client(
        transport=httpx.MockTransport(
            lambda _request: pytest.fail("disallowed request was sent")
        )
    )
    tool = Tool(
        client=client,
        allowed_origins={"https://example.com"},
        allowed_headers={"host"},
    )

    with pytest.raises(ValueError, match="method is not allowed"):
        tool("post", "https://example.com/data", json={"key": "value"})
    with pytest.raises(ValueError, match="header is not allowed"):
        tool("get", "https://example.com/data", headers={"Host": "internal"})


@pytest.mark.unit
def test_allows_explicitly_authorized_header(public_dns):
    client = httpx.Client(transport=httpx.MockTransport(_mock_httpbin))
    tool = Tool(
        client=client,
        allowed_origins={"https://example.com"},
        allowed_headers={"authorization"},
    )

    result = tool(
        "get",
        "https://example.com/data",
        headers={"Authorization": "Bearer test"},
    )

    assert result["headers"]["authorization"] == "Bearer test"


@pytest.mark.unit
def test_does_not_follow_redirects(public_dns):
    requests = []

    def redirect(request):
        requests.append(request)
        return httpx.Response(
            302, headers={"location": "http://169.254.169.254/latest"}
        )

    client = httpx.Client(
        transport=httpx.MockTransport(redirect), follow_redirects=True
    )
    tool = Tool(client=client, allowed_origins={"https://example.com"})

    with pytest.raises(httpx.HTTPStatusError):
        tool.get("https://example.com/redirect")

    assert [str(request.url) for request in requests] == [
        "https://example.com/redirect"
    ]
