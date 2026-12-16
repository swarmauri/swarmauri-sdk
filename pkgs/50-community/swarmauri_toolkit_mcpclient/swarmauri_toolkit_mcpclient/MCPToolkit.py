"""Discover MCP tools over stdio or Streamable HTTP."""

from collections.abc import Collection, Iterator, Mapping
from contextlib import (
    ExitStack,
    contextmanager,
)
from typing import Literal

import httpx
from anyio.from_thread import start_blocking_portal
from mcp import StdioServerParameters
from swarmauri_base.ComponentBase import ComponentBase
from swarmauri_base.toolkits.ToolkitBase import ToolkitBase

from swarmauri_toolkit_mcpclient.MCPTool import MCPTool


from swarmauri_client_mcp import MCPClient
from swarmauri_client_mcp.MCPClient import _list_tools as _list_tools
from swarmauri_toolkit_client import ClientToolkit
from swarmauri_toolkit_client.ClientToolkit import _agent_name as _agent_name


@ComponentBase.register_type(ToolkitBase, "MCPToolkit")
class MCPToolkit(ClientToolkit):
    """Expose tools discovered during an MCP client session."""

    type: Literal["MCPToolkit"] = "MCPToolkit"

    async def discover(self):
        import asyncio

        portal = self._portal
        self._install(
            await asyncio.wrap_future(
                portal.start_task_soon(self._client.list_tools)
            ),
            MCPTool,
            portal,
        )

    refresh = discover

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
        if isinstance(allowed_tools, str):
            raise TypeError("Pass allowed_tools as a collection of names.")

        with start_blocking_portal() as portal, ExitStack() as connection:
            client = connection.enter_context(
                portal.wrap_async_context_manager(
                    MCPClient.connect(
                        server, headers=headers, auth=auth, timeout=timeout
                    )
                )
            )
            try:
                toolkit = cls(client=client, allowed_tools=allowed_tools)
                toolkit._portal = portal
                toolkit._install(
                    portal.call(client.list_tools), MCPTool, portal
                )
                yield toolkit
            finally:
                connection.close()
