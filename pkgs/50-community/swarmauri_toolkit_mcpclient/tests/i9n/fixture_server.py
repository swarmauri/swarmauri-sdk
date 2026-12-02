"""Serve example tools over the selected MCP transport."""

import sys

from mcp.server.fastmcp import FastMCP

mcp = FastMCP("test", json_response=True)


@mcp.tool()
def sum_values(values: list[int]) -> dict[str, int]:
    """Add the supplied integers."""
    return {"total": sum(values)}


@mcp.tool()
def fail() -> None:
    """Return an MCP tool error."""
    raise ValueError("example MCP failure")


if __name__ == "__main__":
    if len(sys.argv) == 2:
        mcp.settings.port = int(sys.argv[1])
        mcp.run(transport="streamable-http")
    else:
        mcp.run()
