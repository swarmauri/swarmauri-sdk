"""Check paginated discovery and package registration."""

import asyncio
from importlib.metadata import distribution
from unittest.mock import AsyncMock

import httpx
import pytest
from mcp import StdioServerParameters
from mcp.types import ListToolsResult, Tool

from swarmauri_toolkit_mcpclient import MCPToolkit, __version__
from swarmauri_toolkit_mcpclient.MCPToolkit import _agent_name, _list_tools

pytestmark = pytest.mark.unit


def test_package_metadata():
    package = distribution("swarmauri_toolkit_mcpclient")
    assert __version__ == package.version
    (entry,) = package.entry_points.select(
        group="swarmauri.toolkits", name="MCPToolkit"
    )
    assert entry.load() is MCPToolkit


def test_paginated_discovery():
    first = Tool(name="first", inputSchema={"type": "object"})
    second = Tool(name="second", inputSchema={"type": "object"})
    session = AsyncMock()
    session.list_tools.side_effect = [
        ListToolsResult(tools=[first], nextCursor="second-page"),
        ListToolsResult(tools=[second]),
    ]

    assert asyncio.run(_list_tools(session)) == [first, second]
    session.list_tools.assert_awaited_with(cursor="second-page")


def test_repeated_cursor_fails_discovery():
    session = AsyncMock()
    session.list_tools.return_value = ListToolsResult(
        tools=[], nextCursor="repeat"
    )
    with pytest.raises(ValueError, match="repeated"):
        asyncio.run(_list_tools(session))


def test_agent_aliases_are_distinct():
    assert _agent_name("same_name") == "same_name"
    assert _agent_name("same.name") != _agent_name("same/name")
    assert len(_agent_name("name" * 20)) == 64


def test_http_auth_rejects_stdio_and_conflicting_header():
    auth = httpx.BasicAuth("test", "test")
    with pytest.raises(ValueError, match="only to HTTP"):
        with MCPToolkit.connect(
            StdioServerParameters(command="unused"), auth=auth
        ):
            pytest.fail("A stdio connection accepted HTTP auth")
    with pytest.raises(
        ValueError, match="either auth or an Authorization header"
    ):
        with MCPToolkit.connect(
            "https://tools.example.test/mcp",
            auth=auth,
            headers={"authorization": "Bearer test"},
        ):
            pytest.fail("Multiple client authentication sources were accepted")
