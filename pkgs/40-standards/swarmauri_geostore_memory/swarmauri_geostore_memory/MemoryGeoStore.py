from math import isfinite
from typing import Literal

from pydantic import Field, PrivateAttr, SerializeAsAny
from swarmauri_base.ComponentBase import ComponentBase
from swarmauri_base.geo_stores import GeoStoreBase
from swarmauri_base.metrics.MetricBase import MetricBase
from swarmauri_core.geo_stores import GeoBounds, GeoHit, GeoPoint, GeoRecord
from swarmauri_metric_haversine import HaversineMetric


@ComponentBase.register_type(GeoStoreBase, "MemoryGeoStore")
class MemoryGeoStore(GeoStoreBase):
    """Reference point store using a configurable metric in meters."""

    type: Literal["MemoryGeoStore"] = "MemoryGeoStore"
    metric: SerializeAsAny[MetricBase] = Field(default_factory=HaversineMetric)
    _records: dict[str, GeoRecord] = PrivateAttr(default_factory=dict)

    def put(self, record: GeoRecord) -> None:
        self._records[record.id] = record

    def get(self, record_id: str) -> GeoRecord | None:
        return self._records.get(record_id)

    def delete(self, record_id: str) -> None:
        self._records.pop(record_id, None)

    def _ranked(self, origin: GeoPoint) -> list[GeoHit]:
        hits = (
            GeoHit(record, self.metric.distance(origin, record.point))
            for record in self._records.copy().values()
        )
        return sorted(hits, key=lambda hit: (hit.distance_m, hit.record.id))

    def nearest(self, origin: GeoPoint, limit: int) -> list[GeoHit]:
        if limit < 0:
            raise ValueError("limit must be non-negative")
        return self._ranked(origin)[:limit] if limit else []

    def within_radius(self, origin: GeoPoint, radius_m: float) -> list[GeoHit]:
        if not isfinite(radius_m) or radius_m < 0:
            raise ValueError("radius_m must be finite and non-negative")
        return [
            hit for hit in self._ranked(origin) if hit.distance_m <= radius_m
        ]

    def within_bbox(self, bounds: GeoBounds) -> list[GeoRecord]:
        return [
            record
            for record in sorted(
                self._records.copy().values(), key=lambda item: item.id
            )
            if bounds.contains(record.point)
        ]
