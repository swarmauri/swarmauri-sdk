"""Check paginated discovery and package registration."""

import asyncio
from importlib.metadata import entry_points, version
from unittest.mock import AsyncMock

import pytest
from mcp.types import ListToolsResult, Tool

from swarmauri_toolkit_mcp import MCPToolkit, __version__
from swarmauri_toolkit_mcp.MCPToolkit import _agent_name, _list_tools

pytestmark = pytest.mark.unit


def test_package_metadata():
    assert __version__ == version("swarmauri_toolkit_mcp")
    entry = entry_points(group="swarmauri.toolkits", name="MCPToolkit")
    assert next(iter(entry)).load() is MCPToolkit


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
