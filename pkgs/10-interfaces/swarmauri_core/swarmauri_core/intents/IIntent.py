"""A missing operation means the caller must clarify before dispatch."""

from abc import ABC, abstractmethod
from typing import Self, Any


class IIntent(ABC):
    """A missing operation means the caller must clarify before dispatch."""

    operation: str | None
    question: str

    @abstractmethod
    def to_payload(self) -> dict[str, object]:
        """Return only the domain fields without component metadata."""

    @abstractmethod
    def revised(self, **changes: object) -> Self:
        """Return a validated copy with the requested changes."""
