"""Adapt a discovered MCP tool to the Swarmauri tool interface."""

import asyncio
from typing import Any, Literal

from anyio.from_thread import BlockingPortal
from mcp import ClientSession
from pydantic import PrivateAttr
from swarmauri_base.ComponentBase import ComponentBase
from swarmauri_base.tools.ToolBase import ToolBase


@ComponentBase.register_type(ToolBase, "MCPTool")
class MCPTool(ToolBase):
    """Forward keyword arguments to a tool on a connected MCP server."""

    type: Literal["MCPTool"] = "MCPTool"
    remote_name: str
    input_schema: dict[str, Any]
    _connection: tuple[BlockingPortal, ClientSession] | None = PrivateAttr(
        default=None
    )

    async def _invoke(
        self, session: ClientSession, arguments: dict[str, Any]
    ) -> dict[str, Any]:
        result = await session.call_tool(self.remote_name, arguments=arguments)
        return result.model_dump(mode="json", by_alias=True, exclude_none=True)

    def _connected(self) -> tuple[BlockingPortal, ClientSession]:
        if self._connection is None:
            raise RuntimeError(
                "Discover MCP tools inside MCPToolkit.connect()."
            )
        return self._connection

    def __call__(self, /, **arguments: Any) -> dict[str, Any]:
        """Call the remote tool and return its JSON-compatible MCP result."""
        portal, session = self._connected()
        return portal.call(self._invoke, session, arguments)

    call = __call__

    async def acall(self, /, **arguments: Any) -> dict[str, Any]:
        """Call the remote tool without blocking an asyncio event loop."""
        portal, session = self._connected()
        return await asyncio.wrap_future(
            portal.start_task_soon(self._invoke, session, arguments)
        )
