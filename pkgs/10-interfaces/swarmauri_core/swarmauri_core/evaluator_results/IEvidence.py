"""Reference the origin and reliability of an observation."""

from abc import ABC, abstractmethod
from typing import Self, Literal


class IEvidence(ABC):
    """Reference the origin and reliability of an observation."""

    location: str
    revision: str
    method: str
    level: Literal["observed", "claimed", "unavailable", "verified"]
    digest: str
    timestamp: str

    @abstractmethod
    def to_payload(self) -> dict[str, object]:
        """Return only the versioned evaluation fields."""

    @abstractmethod
    def revised(self, **changes: object) -> Self:
        """Validate an updated copy without modifying the original."""
