"""Exercise SDK OAuth providers through MCP tool discovery and invocation."""

from base64 import b64decode, urlsafe_b64encode
from hashlib import sha256
import json
from types import SimpleNamespace
from urllib.parse import parse_qs

import httpx
from mcp.client.auth import OAuthClientProvider, TokenStorage
from mcp.client.auth import oauth2
from mcp.client.auth.extensions.client_credentials import (
    ClientCredentialsOAuthProvider,
)
from mcp.shared import auth_utils
from mcp.shared.auth import OAuthClientInformationFull, OAuthClientMetadata
from pydantic import AnyUrl
import pytest

from swarmauri_toolkit_mcpclient import MCPToolkit

RESOURCE = "https://tools.example.test/mcp"
ISSUER = "https://auth.example.test"
REDIRECT = AnyUrl("https://app.example.test/oauth/callback")
PRM_PATH = "/.well-known/oauth-protected-resource/mcp"
ASM_PATH = "/.well-known/oauth-authorization-server"


class MemoryStorage(TokenStorage):
    """Record the credentials issued to one agent in the test."""

    def __init__(self, client_info=None):
        self.tokens = None
        self.client_info = client_info

    async def get_tokens(self):
        return self.tokens

    async def set_tokens(self, tokens):
        self.tokens = tokens

    async def get_client_info(self):
        return self.client_info

    async def set_client_info(self, client_info):
        self.client_info = client_info


@pytest.fixture
def oauth_server(monkeypatch):
    """Serve OAuth metadata, token grants, and MCP requests in memory."""
    clock = SimpleNamespace(now=1000, time=lambda: clock.now)
    monkeypatch.setattr(oauth2, "time", clock)
    monkeypatch.setattr(auth_utils, "time", clock)
    issued = {}
    grants = []
    codes = {}

    def token_response(request):
        assert request.url == httpx.URL(f"{ISSUER}/token")
        form = {
            key: values[0]
            for key, values in parse_qs(request.content.decode()).items()
        }
        assert form["resource"] == RESOURCE
        grant = form["grant_type"]
        if grant == "client_credentials":
            scheme, credential = request.headers["Authorization"].split(" ", 1)
            assert scheme == "Basic"
            agent, secret = b64decode(credential).decode().split(":", 1)
            assert secret == f"secret-{agent}"
        elif grant == "authorization_code":
            agent = form["client_id"]
            challenge = urlsafe_b64encode(
                sha256(form["code_verifier"].encode()).digest()
            )
            assert challenge.decode().rstrip("=") == codes.pop(form["code"])
        else:
            assert grant == "refresh_token"
            agent = form["client_id"]
            assert form["refresh_token"] == f"refresh-{agent}-1"
        grants.append((agent, grant))
        sequence = len(grants)
        access_token = f"access-{agent}-{sequence}"
        issued[access_token] = {"agent": agent, "issued": sequence}
        payload = {
            "access_token": access_token,
            "token_type": "Bearer",
            "expires_in": 60,
        }
        if grant != "client_credentials":
            payload["refresh_token"] = f"refresh-{agent}-{sequence}"
        return httpx.Response(200, json=payload)

    def handle(request):
        if request.url.path == PRM_PATH:
            return httpx.Response(
                200,
                json={"resource": RESOURCE, "authorization_servers": [ISSUER]},
            )
        if request.url.path == ASM_PATH:
            return httpx.Response(
                200,
                json={
                    "issuer": ISSUER,
                    "authorization_endpoint": f"{ISSUER}/authorize",
                    "token_endpoint": f"{ISSUER}/token",
                    "code_challenge_methods_supported": ["S256"],
                },
            )
        if request.url.path == "/token":
            return token_response(request)

        assert request.url == httpx.URL(RESOURCE)
        bearer = request.headers.get("Authorization", "").removeprefix(
            "Bearer "
        )
        if bearer not in issued:
            return httpx.Response(
                401,
                headers={
                    "WWW-Authenticate": (
                        f'Bearer resource_metadata="https://tools.example.test{PRM_PATH}"'
                    )
                },
            )
        if request.method == "GET":
            return httpx.Response(405)

        message = json.loads(request.content)
        method = message["method"]
        if method == "initialize":
            result = {
                "protocolVersion": message["params"]["protocolVersion"],
                "capabilities": {"tools": {}},
                "serverInfo": {"name": "identity-tools", "version": "1"},
            }
        elif method == "notifications/initialized":
            return httpx.Response(202)
        elif method == "tools/list":
            result = {
                "tools": [
                    {
                        "name": "identity",
                        "inputSchema": {"type": "object"},
                        "outputSchema": {
                            "type": "object",
                            "properties": {
                                "agent": {"type": "string"},
                                "issued": {"type": "integer"},
                            },
                            "required": ["agent", "issued"],
                        },
                    }
                ]
            }
        else:
            assert method == "tools/call"
            assert message["params"]["name"] == "identity"
            assert message["params"]["arguments"] == {}
            result = {
                "content": [],
                "structuredContent": issued[bearer],
            }
        return httpx.Response(
            200,
            json={
                "jsonrpc": "2.0",
                "id": message["id"],
                "result": result,
            },
        )

    async_client = httpx.AsyncClient

    def make_client(**kwargs):
        return async_client(transport=httpx.MockTransport(handle), **kwargs)

    monkeypatch.setattr(httpx, "AsyncClient", make_client)
    return SimpleNamespace(clock=clock, grants=grants, codes=codes)


@pytest.mark.i9n
def test_service_credentials_are_independent_for_each_agent(oauth_server):
    def connect(agent, storage):
        return MCPToolkit.connect(
            RESOURCE,
            auth=ClientCredentialsOAuthProvider(
                server_url=RESOURCE,
                issuer=ISSUER,
                client_id=agent,
                client_secret=f"secret-{agent}",
                storage=storage,
            ),
        )

    alpha, beta = MemoryStorage(), MemoryStorage()
    with connect("alpha", alpha) as first, connect("beta", beta) as second:
        tool = first.get_tool_by_name("identity")
        assert tool()["structuredContent"]["agent"] == "alpha"
        assert (
            second.get_tool_by_name("identity")()["structuredContent"]["agent"]
            == "beta"
        )

        oauth_server.clock.now += 61
        assert tool()["structuredContent"] == {
            "agent": "alpha",
            "issued": 3,
        }

    assert oauth_server.grants == [
        ("alpha", "client_credentials"),
        ("beta", "client_credentials"),
        ("alpha", "client_credentials"),
    ]
    assert alpha.tokens.access_token == "access-alpha-3"
    assert beta.tokens.access_token == "access-beta-2"


@pytest.mark.i9n
def test_delegated_oauth_acquires_and_rotates_refresh_token(oauth_server):
    storage = MemoryStorage(
        OAuthClientInformationFull(
            client_id="delegated",
            issuer=ISSUER,
            redirect_uris=[REDIRECT],
            token_endpoint_auth_method="none",
        )
    )
    state = None

    async def redirect_handler(url):
        nonlocal state
        params = httpx.URL(url).params
        assert params["code_challenge_method"] == "S256"
        assert params["resource"] == RESOURCE
        oauth_server.codes["test-code"] = params["code_challenge"]
        state = params["state"]

    async def callback_handler():
        return "test-code", state

    auth = OAuthClientProvider(
        server_url=RESOURCE,
        client_metadata=OAuthClientMetadata(
            redirect_uris=[REDIRECT],
            grant_types=["authorization_code", "refresh_token"],
        ),
        storage=storage,
        redirect_handler=redirect_handler,
        callback_handler=callback_handler,
    )
    with MCPToolkit.connect(RESOURCE, auth=auth) as toolkit:
        tool = toolkit.get_tool_by_name("identity")
        assert tool()["structuredContent"]["issued"] == 1

        oauth_server.clock.now += 61
        assert tool()["structuredContent"]["issued"] == 2

    assert storage.tokens.refresh_token == "refresh-delegated-2"
    assert oauth_server.grants == [
        ("delegated", "authorization_code"),
        ("delegated", "refresh_token"),
    ]
