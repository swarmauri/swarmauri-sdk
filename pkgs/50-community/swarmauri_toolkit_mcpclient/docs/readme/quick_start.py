"""Discover and call a tool on the example stdio MCP server."""

from pathlib import Path
import sys

from mcp import StdioServerParameters

from swarmauri_toolkit_mcpclient import MCPToolkit


if __name__ == "__main__":
    fixture = (
        Path(__file__).resolve().parents[2] / "tests/i9n/fixture_server.py"
    )
    server = StdioServerParameters(command=sys.executable, args=[str(fixture)])
    with MCPToolkit.connect(server, allowed_tools={"sum_values"}) as toolkit:
        result = toolkit.get_tool_by_name("sum_values")(values=[2, 3])
        print(result["structuredContent"])
