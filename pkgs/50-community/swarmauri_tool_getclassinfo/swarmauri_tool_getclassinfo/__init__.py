"""Provide the GetClassInfoTool community plugin."""

import tomllib
from importlib.metadata import PackageNotFoundError, version
from pathlib import Path

from .GetClassInfoTool import GetClassInfoTool

__all__ = ["GetClassInfoTool"]

try:
    __version__ = version("swarmauri_tool_getclassinfo")
except PackageNotFoundError:
    with (Path(__file__).resolve().parents[1] / "pyproject.toml").open(
        "rb"
    ) as metadata:
        __version__ = tomllib.load(metadata)["project"]["version"]
