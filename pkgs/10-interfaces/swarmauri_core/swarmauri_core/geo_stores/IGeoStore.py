"""Contracts for point-based geographic search."""

from abc import ABC, abstractmethod
from .IGeoPoint import IGeoPoint as IGeoPoint
from .IGeoBounds import IGeoBounds as IGeoBounds
from .IGeoRecord import IGeoRecord as IGeoRecord
from .IGeoHit import IGeoHit as IGeoHit


class IGeoStore(ABC):
    """Point records with stable IDs and metre-based distance queries."""

    @abstractmethod
    def put(self, record: IGeoRecord) -> None:
        """Insert or replace a record by ID."""

    @abstractmethod
    def get(self, record_id: str) -> IGeoRecord | None:
        """Return a record or None if it is absent."""

    @abstractmethod
    def delete(self, record_id: str) -> None:
        """Remove a record if present."""

    @abstractmethod
    def nearest(self, origin: IGeoPoint, limit: int) -> list[IGeoHit]:
        """Return up to limit hits, sorted by distance and record ID."""

    @abstractmethod
    def within_radius(
        self, origin: IGeoPoint, radius_m: float
    ) -> list[IGeoHit]:
        """Return hits in the inclusive radius, sorted by distance and ID."""

    @abstractmethod
    def within_bbox(self, bounds: IGeoBounds) -> list[IGeoRecord]:
        """Return records in the bounds, ordered by record ID."""
