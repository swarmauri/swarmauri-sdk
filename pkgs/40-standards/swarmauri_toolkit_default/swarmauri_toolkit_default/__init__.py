"""Manage an explicit collection of tools."""

from importlib.metadata import version
from .Toolkit import Toolkit

__version__ = version("swarmauri_toolkit_default")
__all__ = ["Toolkit"]
