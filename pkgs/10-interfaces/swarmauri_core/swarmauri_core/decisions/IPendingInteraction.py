"""A single-use question associated with one execution boundary."""

from abc import ABC, abstractmethod
from typing import Self, Any
from .IDecision import IDecision


class IPendingInteraction(ABC):
    """A single-use question associated with one execution boundary."""

    interaction_id: str
    decision: IDecision
    execution_id: str | None
    revision: int | None

    @abstractmethod
    def to_payload(self) -> dict[str, object]:
        """Return only the domain fields without component metadata."""

    @abstractmethod
    def revised(self, **changes: object) -> Self:
        """Return a validated copy with the requested changes."""
