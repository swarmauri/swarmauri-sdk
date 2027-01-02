import tomllib
from importlib.metadata import PackageNotFoundError, version
from pathlib import Path

from .PDFPlumberParser import PDFPlumberParser

__all__ = ["PDFPlumberParser"]

try:
    __version__ = version("swarmauri_parser_pdfplumber")
except PackageNotFoundError:
    with (Path(__file__).resolve().parents[1] / "pyproject.toml").open(
        "rb"
    ) as metadata:
        __version__ = tomllib.load(metadata)["project"]["version"]
