"""Track a conversation session separately from its retained history."""

from importlib.metadata import version
from .SessionCacheConversation import SessionCacheConversation

__version__ = version("swarmauri_conversation_sessioncache")
__all__ = ["SessionCacheConversation"]
