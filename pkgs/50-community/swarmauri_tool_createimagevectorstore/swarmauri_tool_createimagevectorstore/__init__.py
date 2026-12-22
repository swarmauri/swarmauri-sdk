"""Provide the CreateImageVectorStoreTool community plugin."""

import tomllib
from importlib.metadata import PackageNotFoundError, version
from pathlib import Path

from .CreateImageVectorStoreTool import CreateImageVectorStoreTool

__all__ = ["CreateImageVectorStoreTool"]

try:
    __version__ = version("swarmauri_tool_createimagevectorstore")
except PackageNotFoundError:
    with (Path(__file__).resolve().parents[1] / "pyproject.toml").open(
        "rb"
    ) as metadata:
        __version__ = tomllib.load(metadata)["project"]["version"]
