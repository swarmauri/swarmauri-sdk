"""Load trusted application code as an in-memory Python module."""

from importlib.metadata import version
from .ImportMemoryModuleTool import ImportMemoryModuleTool

__version__ = version("swarmauri_tool_importmemorymodule")
__all__ = ["ImportMemoryModuleTool"]
