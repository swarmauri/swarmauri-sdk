"""Report a matching record and its distance in metres."""

from abc import ABC, abstractmethod
from typing import Self
from .IGeoRecord import IGeoRecord


class IGeoHit(ABC):
    """Report a matching record and its distance in metres."""

    record: IGeoRecord
    distance_m: float

    @abstractmethod
    def to_payload(self) -> dict[str, object]:
        """Return domain fields without component metadata."""

    @abstractmethod
    def revised(self, **changes: object) -> Self:
        """Return a validated copy with the supplied changes."""
