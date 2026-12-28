"""Return the next durable scheduling boundary."""

from abc import ABC, abstractmethod
from typing import Self, Any


class IDriverStep(ABC):
    """Return the next durable scheduling boundary."""

    state: dict[str, Any]
    completed: bool
    waiting: bool
    result: Any

    @abstractmethod
    def to_payload(self) -> dict[str, object]:
        """Return only the domain fields without component metadata."""

    @abstractmethod
    def revised(self, **changes: object) -> Self:
        """Return a validated copy with the requested changes."""
