"""Identify a subject at a specific revision."""

from abc import ABC, abstractmethod
from typing import Self, Literal


class ISubjectRef(ABC):
    """Identify a subject at a specific revision."""

    kind: str
    id: str
    revision: str

    @abstractmethod
    def to_payload(self) -> dict[str, object]:
        """Return only the versioned evaluation fields."""

    @abstractmethod
    def revised(self, **changes: object) -> Self:
        """Validate an updated copy without modifying the original."""
