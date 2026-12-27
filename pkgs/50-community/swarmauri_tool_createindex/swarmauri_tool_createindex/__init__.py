"""Provide the CreateIndexTool community plugin."""

import tomllib
from importlib.metadata import PackageNotFoundError, version
from pathlib import Path

from .CreateIndexTool import CreateIndexTool

__all__ = ["CreateIndexTool"]

try:
    __version__ = version("swarmauri_tool_createindex")
except PackageNotFoundError:
    with (Path(__file__).resolve().parents[1] / "pyproject.toml").open(
        "rb"
    ) as metadata:
        __version__ = tomllib.load(metadata)["project"]["version"]
