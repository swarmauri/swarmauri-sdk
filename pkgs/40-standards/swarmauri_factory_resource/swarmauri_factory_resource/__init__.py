"""Construct registered resources by family and type."""

from importlib.metadata import version
from .Factory import Factory

__version__ = version("swarmauri_factory_resource")
__all__ = ["Factory"]
