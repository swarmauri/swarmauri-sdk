"""Associate an identifier with a WGS84 point."""

from abc import ABC, abstractmethod
from typing import Self
from .IGeoPoint import IGeoPoint


class IGeoRecord(ABC):
    """Associate an identifier with a WGS84 point."""

    id: str
    point: IGeoPoint

    @abstractmethod
    def to_payload(self) -> dict[str, object]:
        """Return domain fields without component metadata."""

    @abstractmethod
    def revised(self, **changes: object) -> Self:
        """Return a validated copy with the supplied changes."""
