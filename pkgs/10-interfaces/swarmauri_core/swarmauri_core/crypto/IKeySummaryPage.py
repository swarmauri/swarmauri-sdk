"""Return a page of key summaries with an optional cursor."""

from abc import ABC, abstractmethod
from typing import Self
from .IKeySummary import IKeySummary


class IKeySummaryPage(ABC):
    """Return a page of key summaries with an optional cursor."""

    items: tuple[IKeySummary, ...]
    next_cursor: str | None

    @abstractmethod
    def to_payload(self) -> dict[str, object]:
        """Return domain fields without component metadata."""

    @abstractmethod
    def revised(self, **changes: object) -> Self:
        """Return a validated copy with the supplied changes."""
