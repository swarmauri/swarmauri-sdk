"""Standalone ToolExecutor implementation."""

from importlib.metadata import version

from .ToolExecutor import ToolExecutor

__version__ = version("swarmauri-toolexecutor-default")
__all__ = ["ToolExecutor"]
