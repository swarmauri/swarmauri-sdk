"""A point-in-time view of the actions a host is willing to consider."""

from abc import ABC, abstractmethod
from typing import Self, Any
from .IDecision import IDecision


class IDecisionObservation(ABC):
    """A point-in-time view of the actions a host is willing to consider."""

    task_id: str
    objective: str
    states: tuple[tuple[str, str], ...]
    allowed: tuple[IDecision, ...]
    answers: tuple[tuple[str, str], ...]
    instructions: tuple[str, ...]
    results: tuple[tuple[str, str], ...]

    @abstractmethod
    def to_payload(self) -> dict[str, object]:
        """Return only the domain fields without component metadata."""

    @abstractmethod
    def revised(self, **changes: object) -> Self:
        """Return a validated copy with the requested changes."""
