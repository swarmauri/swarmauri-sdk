"""Represent user input without reading attachment paths during validation."""

from importlib.metadata import version
from .HumanMessage import HumanMessage

__version__ = version("swarmauri_message_human")
__all__ = ["HumanMessage"]
