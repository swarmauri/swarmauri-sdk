"""Identify a process owned by one backend instance."""

from abc import ABC, abstractmethod
from typing import Self


class IProcessHandle(ABC):
    """Identify a process owned by one backend instance."""

    id: str

    @abstractmethod
    def to_payload(self) -> dict[str, object]:
        """Return domain fields without component metadata."""

    @abstractmethod
    def revised(self, **changes: object) -> Self:
        """Return a validated copy with the supplied changes."""
