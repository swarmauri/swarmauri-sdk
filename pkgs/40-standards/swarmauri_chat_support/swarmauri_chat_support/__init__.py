"""Share HTTP chat and tool-call handling across model providers."""

from importlib.metadata import version
from .provider_chat_transport import format_messages

__version__ = version("swarmauri_chat_support")
__all__ = ["format_messages"]
