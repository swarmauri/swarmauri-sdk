"""Context web-search tool for Swarmauri."""

from importlib.metadata import PackageNotFoundError, version
from pathlib import Path
import tomllib

from .ContextSearchTool import ContextSearchTool

__all__ = ["ContextSearchTool"]

try:
    __version__ = version("swarmauri_tool_contextsearch")
except PackageNotFoundError:
    __version__ = tomllib.loads(
        (Path(__file__).parents[1] / "pyproject.toml").read_text()
    )["project"]["version"]
