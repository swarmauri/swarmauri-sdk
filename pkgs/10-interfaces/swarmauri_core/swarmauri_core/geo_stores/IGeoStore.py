"""Contracts for point-based geographic search."""

from abc import ABC, abstractmethod
from dataclasses import dataclass
from math import isfinite


@dataclass(frozen=True)
class GeoPoint:
    """Canonical WGS84 latitude and longitude in degrees, without altitude."""

    latitude: float
    longitude: float

    def __post_init__(self) -> None:
        if not isfinite(self.latitude) or not -90 <= self.latitude <= 90:
            raise ValueError("latitude must be finite and within [-90, 90]")
        if not isfinite(self.longitude) or not -180 <= self.longitude <= 180:
            raise ValueError("longitude must be finite and within [-180, 180]")
        if abs(self.latitude) == 90:
            object.__setattr__(self, "longitude", 0.0)
        elif self.longitude == 180:
            object.__setattr__(self, "longitude", -180.0)


@dataclass(frozen=True)
class GeoBounds:
    """Inclusive bounds. West greater than east crosses the antimeridian."""

    south: float
    west: float
    north: float
    east: float

    def __post_init__(self) -> None:
        if not -90 <= self.south <= self.north <= 90:
            raise ValueError(
                "latitude bounds must be ordered within [-90, 90]"
            )
        if not (-180 <= self.west <= 180 and -180 <= self.east <= 180):
            raise ValueError("longitude bounds must be within [-180, 180]")

    def contains(self, point: GeoPoint) -> bool:
        if not self.south <= point.latitude <= self.north:
            return False
        if abs(point.latitude) == 90:
            return True
        longitudes = (
            (-180, 180) if point.longitude == -180 else (point.longitude,)
        )
        if self.west <= self.east:
            return any(self.west <= lon <= self.east for lon in longitudes)
        return any(lon >= self.west or lon <= self.east for lon in longitudes)


@dataclass(frozen=True)
class GeoRecord:
    id: str
    point: GeoPoint

    def __post_init__(self) -> None:
        if not self.id:
            raise ValueError("record id must not be empty")


@dataclass(frozen=True)
class GeoHit:
    record: GeoRecord
    distance_m: float


class IGeoStore(ABC):
    """Point records with stable IDs and metre-based distance queries."""

    @abstractmethod
    def put(self, record: GeoRecord) -> None:
        """Insert or replace a record by ID."""

    @abstractmethod
    def get(self, record_id: str) -> GeoRecord | None:
        """Return a record or None if it is absent."""

    @abstractmethod
    def delete(self, record_id: str) -> None:
        """Remove a record if present."""

    @abstractmethod
    def nearest(self, origin: GeoPoint, limit: int) -> list[GeoHit]:
        """Return up to limit hits, sorted by distance and record ID."""

    @abstractmethod
    def within_radius(self, origin: GeoPoint, radius_m: float) -> list[GeoHit]:
        """Return hits in the inclusive radius, sorted by distance and ID."""

    @abstractmethod
    def within_bbox(self, bounds: GeoBounds) -> list[GeoRecord]:
        """Return records in the bounds, ordered by record ID."""
