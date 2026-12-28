"""A model response and the original items needed to continue."""

from abc import ABC, abstractmethod
from typing import Any, Self
from .IProposedToolCall import IProposedToolCall


class IToolStep(ABC):
    """A model response and the original items needed to continue."""

    items: list[dict[str, Any]]
    calls: list[IProposedToolCall]
    content: str | None

    @abstractmethod
    def to_payload(self) -> dict[str, object]:
        """Return domain fields without component metadata."""

    @abstractmethod
    def revised(self, **changes: object) -> Self:
        """Return a validated copy with the supplied changes."""
