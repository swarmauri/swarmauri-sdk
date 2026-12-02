"""Expose the MCP client toolkit and its remote tool adapter."""

from importlib.metadata import version

from swarmauri_toolkit_mcp.MCPToolkit import MCPToolkit
from swarmauri_toolkit_mcp.MCPTool import MCPTool

__version__ = version("swarmauri_toolkit_mcp")
__all__ = ["MCPTool", "MCPToolkit", "__version__"]
