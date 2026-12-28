"""Canonical WGS84 latitude and longitude in degrees, without altitude."""

from abc import ABC, abstractmethod
from typing import Self


class IGeoPoint(ABC):
    """Canonical WGS84 latitude and longitude in degrees, without altitude."""

    latitude: float
    longitude: float

    @abstractmethod
    def to_payload(self) -> dict[str, object]:
        """Return domain fields without component metadata."""

    @abstractmethod
    def revised(self, **changes: object) -> Self:
        """Return a validated copy with the supplied changes."""
