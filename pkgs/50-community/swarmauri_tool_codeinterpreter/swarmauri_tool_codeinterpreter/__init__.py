"""Run Python snippets in a resource-limited Docker container."""

from importlib.metadata import version
from .CodeInterpreterTool import CodeInterpreterTool

__version__ = version("swarmauri_tool_codeinterpreter")
__all__ = ["CodeInterpreterTool"]
