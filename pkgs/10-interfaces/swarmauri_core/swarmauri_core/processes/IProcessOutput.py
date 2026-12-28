"""Return a bounded page of output and its continuation cursor."""

from abc import ABC, abstractmethod
from typing import Self
from .IProcessEvent import IProcessEvent


class IProcessOutput(ABC):
    """Return a bounded page of output and its continuation cursor."""

    events: tuple[IProcessEvent, ...]
    cursor: int
    truncated: bool

    @abstractmethod
    def to_payload(self) -> dict[str, object]:
        """Return domain fields without component metadata."""

    @abstractmethod
    def revised(self, **changes: object) -> Self:
        """Return a validated copy with the supplied changes."""
