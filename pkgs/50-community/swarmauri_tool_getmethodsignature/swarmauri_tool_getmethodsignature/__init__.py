import tomllib
from pathlib import Path
from importlib.metadata import PackageNotFoundError, version

from .GetMethodSignatureTool import GetMethodSignatureTool


__all__ = ["GetMethodSignatureTool"]

try:
    __version__ = version("swarmauri_tool_getmethodsignature")
except PackageNotFoundError:
    with (Path(__file__).resolve().parents[1] / "pyproject.toml").open(
        "rb"
    ) as f:
        __version__ = tomllib.load(f)["project"]["version"]
