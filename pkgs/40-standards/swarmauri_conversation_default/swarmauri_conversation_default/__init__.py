"""Store an ordered conversation history in memory."""

from importlib.metadata import version
from .Conversation import Conversation

__version__ = version("swarmauri_conversation_default")
__all__ = ["Conversation"]
