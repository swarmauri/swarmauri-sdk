"""Describe cooperative control supported by an execution driver."""

from abc import ABC, abstractmethod
from typing import Self, Any


class IExecutionCapabilities(ABC):
    """Describe cooperative control supported by an execution driver."""

    pause: bool
    resume: bool
    stop: bool

    @abstractmethod
    def to_payload(self) -> dict[str, object]:
        """Return only the domain fields without component metadata."""

    @abstractmethod
    def revised(self, **changes: object) -> Self:
        """Return a validated copy with the requested changes."""
