"""Standalone DynamicRuntimeTool implementation."""

from importlib.metadata import version

from ._dynamic_runtime_tool import DynamicRuntimeTool, ExpressionTool
from ._tool_factory import build_tool_from_spec

__version__ = version("swarmauri-tool-dynamic")
__all__ = ["ExpressionTool", "DynamicRuntimeTool", "build_tool_from_spec"]
