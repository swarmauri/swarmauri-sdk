"""Inspect Python objects and method signatures for SDK integrations."""

from importlib.metadata import version
from .get_class_hash import get_class_hash

__version__ = version("swarmauri_reflection")
__all__ = ["get_class_hash"]
