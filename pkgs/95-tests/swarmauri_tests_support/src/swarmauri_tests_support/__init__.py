"""Apply time limits to SDK test functions."""

from importlib.metadata import version
from .timeout_wrapper import timeout

__version__ = version("swarmauri_tests_support")
__all__ = ["timeout"]
