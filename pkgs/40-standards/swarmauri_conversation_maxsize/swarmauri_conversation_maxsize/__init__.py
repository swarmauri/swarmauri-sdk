"""Limit conversation history to the configured message count."""

from importlib.metadata import version
from .MaxSizeConversation import MaxSizeConversation

__version__ = version("swarmauri_conversation_maxsize")
__all__ = ["MaxSizeConversation"]
