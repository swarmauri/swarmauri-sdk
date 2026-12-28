"""Standalone Parameter implementation."""

from importlib.metadata import version

from .Parameter import Parameter

__version__ = version("swarmauri-parameter-default")
__all__ = ["Parameter"]
