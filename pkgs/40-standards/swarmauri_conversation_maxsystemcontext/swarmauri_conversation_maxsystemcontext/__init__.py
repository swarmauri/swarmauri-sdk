"""Reserve system context while trimming conversation history."""

from importlib.metadata import version
from .MaxSystemContextConversation import MaxSystemContextConversation

__version__ = version("swarmauri_conversation_maxsystemcontext")
__all__ = ["MaxSystemContextConversation"]
