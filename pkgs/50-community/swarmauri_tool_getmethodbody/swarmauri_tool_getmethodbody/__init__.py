"""Provide the GetMethodBodyTool community plugin."""

import tomllib
from importlib.metadata import PackageNotFoundError, version
from pathlib import Path

from .GetMethodBodyTool import GetMethodBodyTool

__all__ = ["GetMethodBodyTool"]

try:
    __version__ = version("swarmauri_tool_getmethodbody")
except PackageNotFoundError:
    with (Path(__file__).resolve().parents[1] / "pyproject.toml").open(
        "rb"
    ) as metadata:
        __version__ = tomllib.load(metadata)["project"]["version"]
