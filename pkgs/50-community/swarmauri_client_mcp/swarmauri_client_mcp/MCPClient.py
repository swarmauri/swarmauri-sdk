from pydantic import PrivateAttr
from swarmauri_base.clients import ClientBase
from swarmauri_core.tools.IToolDiscovery import IToolDiscovery
from swarmauri_core.tools.IToolInvocation import IToolInvocation
from swarmauri_tooldefinition_default import ToolDefinition


from collections.abc import AsyncIterator, Mapping
from contextlib import (
    AsyncExitStack,
    asynccontextmanager,
)
from datetime import timedelta
from typing import Literal

import httpx
from mcp import ClientSession, StdioServerParameters
from mcp.client.stdio import stdio_client
from mcp.client.streamable_http import streamable_http_client
from mcp.types import Tool
from swarmauri_base.ComponentBase import ComponentBase


@asynccontextmanager
async def _connect(
    server: str | StdioServerParameters,
    headers: Mapping[str, str] | None,
    auth: httpx.Auth | None,
    timeout: float,
) -> AsyncIterator[ClientSession]:
    async with AsyncExitStack() as stack:
        if isinstance(server, str):
            http_client = await stack.enter_async_context(
                httpx.AsyncClient(headers=headers, auth=auth, timeout=timeout)
            )
            read, write, _ = await stack.enter_async_context(
                streamable_http_client(server, http_client=http_client)
            )
        else:
            read, write = await stack.enter_async_context(stdio_client(server))
        session = await stack.enter_async_context(
            ClientSession(
                read, write, read_timeout_seconds=timedelta(seconds=timeout)
            )
        )
        await session.initialize()
        yield session


async def _list_tools(session: ClientSession) -> list[Tool]:
    tools: list[Tool] = []
    cursors: set[str] = set()
    page = await session.list_tools()
    while True:
        tools.extend(page.tools)
        cursor = page.nextCursor
        if cursor is None:
            return tools
        if cursor in cursors:
            raise ValueError(
                "The MCP server returned a repeated tools/list cursor."
            )
        cursors.add(cursor)
        page = await session.list_tools(cursor=cursor)


@ComponentBase.register_type(ClientBase, "MCPClient")
class MCPClient(ClientBase, IToolDiscovery, IToolInvocation):
    type: Literal["MCPClient"] = "MCPClient"
    _session: ClientSession | None = PrivateAttr(None)

    def supports(self):
        return frozenset({"discovery", "invocation"})

    @classmethod
    @asynccontextmanager
    async def connect(cls, server, *, headers=None, auth=None, timeout=30):
        if timeout <= 0:
            raise ValueError("MCP request timeout must be positive.")
        if headers is not None and not isinstance(server, str):
            raise ValueError("MCP headers apply only to HTTP connections.")
        if auth is not None:
            if not isinstance(server, str):
                raise ValueError(
                    "MCP HTTP auth applies only to HTTP connections."
                )
            if headers is not None and any(
                name.lower() == "authorization" for name in headers
            ):
                raise ValueError("Use either auth or an Authorization header.")

        async with _connect(server, headers, auth, timeout) as session:
            client = cls()
            client._session = session
            try:
                yield client
            finally:
                client._session = None

    def _connected(self):
        if self._session is None:
            raise RuntimeError(
                "Discover MCP tools inside MCPToolkit.connect()."
            )
        return self._session

    async def list_tools(self):
        return [
            ToolDefinition(
                t.name,
                t.name,
                t.description or "",
                t.inputSchema,
                t.outputSchema,
            )
            for t in await _list_tools(self._connected())
        ]

    async def call_tool(self, reference, arguments):
        result = await self._connected().call_tool(
            reference, arguments=arguments
        )
        return result.model_dump(mode="json", by_alias=True, exclude_none=True)
