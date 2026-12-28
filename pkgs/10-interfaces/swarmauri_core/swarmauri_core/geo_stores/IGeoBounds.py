"""Inclusive bounds. West greater than east crosses the antimeridian."""

from .IGeoPoint import IGeoPoint
from abc import ABC, abstractmethod
from typing import Self


class IGeoBounds(ABC):
    """Inclusive bounds. West greater than east crosses the antimeridian."""

    south: float
    west: float
    north: float
    east: float

    @abstractmethod
    def to_payload(self) -> dict[str, object]:
        """Return domain fields without component metadata."""

    @abstractmethod
    def revised(self, **changes: object) -> Self:
        """Return a validated copy with the supplied changes."""

    @abstractmethod
    def contains(self, point: IGeoPoint) -> bool:
        """Check whether a point lies within these bounds."""
