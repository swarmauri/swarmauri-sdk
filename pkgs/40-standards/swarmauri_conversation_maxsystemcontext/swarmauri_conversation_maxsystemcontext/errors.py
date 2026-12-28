"""Errors raised when trimming the system-context history."""

from swarmauri_base.conversations.IndexErrorWithContext import (
    IndexErrorWithContext as ConversationIndexError,
)


class IndexErrorWithContext(ConversationIndexError):
    """History ended before a complete message pair could be removed."""
