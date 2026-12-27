"""Third-party community package for the Context.dev web search API.

Searches send queries to Context.dev and use the caller's account credits.
See ContextDevSearchTool for data handling and usage details."""

from importlib.metadata import PackageNotFoundError, version
from pathlib import Path
import tomllib

from .ContextDevSearchTool import ContextDevSearchTool

__all__ = ["ContextDevSearchTool"]

try:
    __version__ = version("swarmauri_tool_contextdevsearch")
except PackageNotFoundError:
    __version__ = tomllib.loads(
        (Path(__file__).parents[1] / "pyproject.toml").read_text()
    )["project"]["version"]
