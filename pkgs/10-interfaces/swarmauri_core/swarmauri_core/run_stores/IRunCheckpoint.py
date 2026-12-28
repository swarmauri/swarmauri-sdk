"""An opaque serialized run and its optimistic concurrency revision."""

from abc import ABC, abstractmethod
from typing import Self, Any


class IRunCheckpoint(ABC):
    """An opaque serialized run and its optimistic concurrency revision."""

    run_id: str
    revision: int
    payload: str

    @abstractmethod
    def to_payload(self) -> dict[str, object]:
        """Return only the domain fields without component metadata."""

    @abstractmethod
    def revised(self, **changes: object) -> Self:
        """Return a validated copy with the requested changes."""
