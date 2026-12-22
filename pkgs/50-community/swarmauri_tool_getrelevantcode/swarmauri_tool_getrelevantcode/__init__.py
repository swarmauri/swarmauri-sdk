"""Provide the GetRelevantCodeTool community plugin."""

import tomllib
from importlib.metadata import PackageNotFoundError, version
from pathlib import Path

from .GetRelevantCodeTool import GetRelevantCodeTool

__all__ = ["GetRelevantCodeTool"]

try:
    __version__ = version("swarmauri_tool_getrelevantcode")
except PackageNotFoundError:
    with (Path(__file__).resolve().parents[1] / "pyproject.toml").open(
        "rb"
    ) as metadata:
        __version__ = tomllib.load(metadata)["project"]["version"]
