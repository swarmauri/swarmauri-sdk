from contextlib import closing, contextmanager
from math import degrees, isfinite
from pathlib import Path
import sqlite3
from typing import Literal

from swarmauri_base.ComponentBase import ComponentBase
from swarmauri_base.geo_stores import GeoStoreBase
from swarmauri_core.geo_stores import IGeoBounds
from swarmauri_georecords_default import GeoHit, GeoPoint, GeoRecord
from swarmauri_metric_wgs84 import WGS84GeodesicMetric


@ComponentBase.register_type(GeoStoreBase, "SqliteGeoStore")
class SqliteGeoStore(GeoStoreBase):
    """Persistent geographic points and WGS84 distance queries."""

    type: Literal["SqliteGeoStore"] = "SqliteGeoStore"
    path: Path

    def model_post_init(self, context: object) -> None:
        self.path.parent.mkdir(parents=True, exist_ok=True)
        with self._connect() as connection:
            connection.execute(
                "CREATE TABLE IF NOT EXISTS geo_points "
                "(id TEXT PRIMARY KEY, latitude REAL NOT NULL, "
                "longitude REAL NOT NULL)"
            )
            connection.execute(
                "CREATE INDEX IF NOT EXISTS geo_latitude "
                "ON geo_points(latitude)"
            )

    @contextmanager
    def _connect(self):
        with closing(sqlite3.connect(self.path)) as connection, connection:
            yield connection

    def _records(self, query: str, parameters: tuple = ()) -> list[GeoRecord]:
        with self._connect() as connection:
            return [
                GeoRecord(record_id, GeoPoint(latitude, longitude))
                for record_id, latitude, longitude in connection.execute(
                    query, parameters
                )
            ]

    def put(self, record: GeoRecord) -> None:
        with self._connect() as connection:
            connection.execute(
                "INSERT INTO geo_points VALUES (?, ?, ?) "
                "ON CONFLICT(id) DO UPDATE "
                "SET latitude=excluded.latitude, longitude=excluded.longitude",
                (record.id, record.point.latitude, record.point.longitude),
            )

    def get(self, record_id: str) -> GeoRecord | None:
        records = self._records(
            "SELECT * FROM geo_points WHERE id=?", (record_id,)
        )
        return records[0] if records else None

    def delete(self, record_id: str) -> None:
        with self._connect() as connection:
            connection.execute(
                "DELETE FROM geo_points WHERE id=?", (record_id,)
            )

    @staticmethod
    def _rank(origin: GeoPoint, records: list[GeoRecord]) -> list[GeoHit]:
        metric = WGS84GeodesicMetric()
        return sorted(
            (
                GeoHit(record, metric.distance(origin, record.point))
                for record in records
            ),
            key=lambda hit: (hit.distance_m, hit.record.id),
        )

    def nearest(self, origin: GeoPoint, limit: int) -> list[GeoHit]:
        if limit < 0:
            raise ValueError("limit must be non-negative")
        return (
            self._rank(origin, self._records("SELECT * FROM geo_points"))[
                :limit
            ]
            if limit
            else []
        )

    def within_radius(self, origin: GeoPoint, radius_m: float) -> list[GeoHit]:
        if not isfinite(radius_m) or radius_m < 0:
            raise ValueError("radius_m must be finite and non-negative")
        # 6.3 Mm is smaller than the minimum WGS84 meridian curvature radius.
        # The latitude constraint is a conservative candidate filter.
        lat_delta = degrees(min(radius_m, 21_000_000) / 6_300_000)
        records = self._records(
            "SELECT * FROM geo_points WHERE latitude BETWEEN ? AND ?",
            (
                origin.latitude - lat_delta - 1e-10,
                origin.latitude + lat_delta + 1e-10,
            ),
        )
        return [
            hit
            for hit in self._rank(origin, records)
            if hit.distance_m <= radius_m
        ]

    def within_bbox(self, bounds: IGeoBounds) -> list[GeoRecord]:
        records = self._records(
            "SELECT * FROM geo_points WHERE latitude BETWEEN ? AND ? "
            "ORDER BY id",
            (bounds.south, bounds.north),
        )
        return [record for record in records if bounds.contains(record.point)]
