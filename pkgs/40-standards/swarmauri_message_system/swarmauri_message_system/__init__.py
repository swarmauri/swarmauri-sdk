"""Carry system instructions in a conversation."""

from importlib.metadata import version
from .SystemMessage import SystemMessage

__version__ = version("swarmauri_message_system")
__all__ = ["SystemMessage"]
