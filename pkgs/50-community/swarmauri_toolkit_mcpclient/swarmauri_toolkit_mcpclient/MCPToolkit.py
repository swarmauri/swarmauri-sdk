"""Discover MCP tools over stdio or Streamable HTTP."""

import re
from collections.abc import AsyncIterator, Collection, Iterator, Mapping
from contextlib import (
    AsyncExitStack,
    ExitStack,
    asynccontextmanager,
    contextmanager,
)
from datetime import timedelta
from hashlib import sha256
from typing import Literal

import httpx
from anyio.from_thread import start_blocking_portal
from mcp import ClientSession, StdioServerParameters
from mcp.client.stdio import stdio_client
from mcp.client.streamable_http import streamable_http_client
from mcp.types import Tool
from swarmauri_base.ComponentBase import ComponentBase
from swarmauri_base.toolkits.ToolkitBase import ToolkitBase
from swarmauri_base.tools.ParameterBase import ParameterBase

from swarmauri_toolkit_mcpclient.MCPTool import MCPTool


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


def _agent_name(remote_name: str) -> str:
    if re.fullmatch(r"[A-Za-z0-9_-]{1,64}", remote_name):
        return remote_name
    prefix = re.sub(r"[^A-Za-z0-9_-]", "_", remote_name)[:47]
    digest = sha256(remote_name.encode()).hexdigest()[:16]
    return f"{prefix}_{digest}"


def _parameters(tool: Tool) -> list[ParameterBase]:
    """Project simple fields for converters that use Swarmauri parameters."""
    schema = tool.inputSchema
    required = set(schema.get("required", []))
    parameters = []
    for name, prop in schema.get("properties", {}).items():
        prop = prop if isinstance(prop, dict) else {}
        prop_type = prop.get("type")
        enum = prop.get("enum")
        items = prop.get("items")
        parameters.append(
            ParameterBase(
                name=name,
                description=prop.get("description", ""),
                required=name in required,
                input_type=prop_type
                if isinstance(prop_type, str)
                else "string",
                enum=enum
                if enum and all(isinstance(value, str) for value in enum)
                else None,
                items={
                    key: value
                    for key, value in items.items()
                    if isinstance(value, str)
                }
                if isinstance(items, dict)
                else None,
            )
        )
    return parameters


@ComponentBase.register_type(ToolkitBase, "MCPToolkit")
class MCPToolkit(ToolkitBase):
    """Expose tools discovered during an MCP client session."""

    type: Literal["MCPToolkit"] = "MCPToolkit"

    @classmethod
    @contextmanager
    def connect(
        cls,
        server: str | StdioServerParameters,
        *,
        headers: Mapping[str, str] | None = None,
        auth: httpx.Auth | None = None,
        timeout: float = 30,
        allowed_tools: Collection[str] | None = None,
    ) -> Iterator["MCPToolkit"]:
        """Connect and discover tools for the lifetime of a context.

        Args:
            server: A Streamable HTTP endpoint URL or stdio server parameters.
            headers: Optional authentication or application headers for HTTP.
            auth: Optional HTTP auth provider, such as an MCP OAuth provider.
            timeout: Request timeout in seconds.
            allowed_tools: Original MCP tool names to expose, if specified.

        Yields:
            A toolkit with the discovered tools, bound to the open session.
        """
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
        if isinstance(allowed_tools, str):
            raise TypeError("Pass allowed_tools as a collection of names.")

        with start_blocking_portal() as portal, ExitStack() as connection:
            session = connection.enter_context(
                portal.wrap_async_context_manager(
                    _connect(server, headers, auth, timeout)
                )
            )
            try:
                toolkit = cls()
                remote_names = set()
                for definition in portal.call(_list_tools, session):
                    remote_name = definition.name
                    if (
                        allowed_tools is not None
                        and remote_name not in allowed_tools
                    ):
                        continue
                    name = _agent_name(remote_name)
                    if name in toolkit.tools:
                        raise ValueError(f"Duplicate MCP tool name: {name!r}")
                    tool = MCPTool(
                        name=name,
                        remote_name=remote_name,
                        description=definition.description or "",
                        parameters=_parameters(definition),
                        input_schema=definition.inputSchema,
                    )
                    tool._connection = (portal, session)
                    toolkit.add_tool(tool)
                    remote_names.add(remote_name)

                missing = set(allowed_tools or ()) - remote_names
                if missing:
                    raise ValueError(
                        f"MCP tools not found: {', '.join(sorted(missing))}"
                    )
                yield toolkit
            finally:
                # Keep caller exceptions out of the MCP transport task group.
                connection.close()
