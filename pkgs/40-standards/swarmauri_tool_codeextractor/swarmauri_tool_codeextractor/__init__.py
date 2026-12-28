"""Extract and clean Python source using the syntax tree."""

from importlib.metadata import version
from .CodeExtractorTool import CodeExtractorTool

__version__ = version("swarmauri_tool_codeextractor")
__all__ = ["CodeExtractorTool"]
