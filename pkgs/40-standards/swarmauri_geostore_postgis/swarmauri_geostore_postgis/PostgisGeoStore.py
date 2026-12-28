from contextlib import closing, contextmanager
from math import isfinite
from typing import Any, Callable, Literal

from pydantic import Field
from swarmauri_base.ComponentBase import ComponentBase
from swarmauri_base.geo_stores import GeoStoreBase
from swarmauri_core.geo_stores import IGeoBounds
from swarmauri_georecords_default import GeoHit, GeoPoint, GeoRecord

_RECORD = "id, ST_Y(location::geometry), ST_X(location::geometry)"
_POINT = "ST_SetSRID(ST_MakePoint(%s, %s), 4326)::geography"


def _record(row):
    return GeoRecord(row[0], GeoPoint(row[1], row[2]))


@ComponentBase.register_type(GeoStoreBase, "PostgisGeoStore")
class PostgisGeoStore(GeoStoreBase):
    """Geographic points in PostGIS through a caller-provided connection."""

    type: Literal["PostgisGeoStore"] = "PostgisGeoStore"
    connect: Callable[[], Any] = Field(exclude=True, repr=False)

    @contextmanager
    def _cursor(self):
        with (
            closing(self.connect()) as connection,
            closing(connection.cursor()) as cursor,
        ):
            try:
                yield cursor
                connection.commit()
            except BaseException:
                connection.rollback()
                raise

    def initialize(self) -> None:
        """Create the store schema in a database with PostGIS enabled."""
        with self._cursor() as cursor:
            cursor.execute(
                "CREATE TABLE IF NOT EXISTS swarmauri_geo_points "
                '(id text COLLATE "C" PRIMARY KEY, '
                "location geography(Point, 4326) NOT NULL)"
            )
            cursor.execute(
                "CREATE INDEX IF NOT EXISTS swarmauri_geo_location "
                "ON swarmauri_geo_points USING GIST (location)"
            )
            cursor.execute(
                "CREATE INDEX IF NOT EXISTS swarmauri_geo_latitude "
                "ON swarmauri_geo_points (ST_Y(location::geometry))"
            )

    def put(self, record: GeoRecord) -> None:
        with self._cursor() as cursor:
            cursor.execute(
                f"INSERT INTO swarmauri_geo_points VALUES (%s, {_POINT}) "
                "ON CONFLICT(id) DO UPDATE SET location=excluded.location",
                (record.id, record.point.longitude, record.point.latitude),
            )

    def get(self, record_id: str) -> GeoRecord | None:
        with self._cursor() as cursor:
            cursor.execute(
                f"SELECT {_RECORD} FROM swarmauri_geo_points WHERE id=%s",
                (record_id,),
            )
            row = cursor.fetchone()
        return _record(row) if row is not None else None

    def delete(self, record_id: str) -> None:
        with self._cursor() as cursor:
            cursor.execute(
                "DELETE FROM swarmauri_geo_points WHERE id=%s", (record_id,)
            )

    def nearest(self, origin: GeoPoint, limit: int) -> list[GeoHit]:
        if limit < 0:
            raise ValueError("limit must be non-negative")
        if not limit:
            return []
        # A spherical k-NN shortlist establishes an upper bound on the
        # spheroidal k-th distance. The final query considers the entire bound.
        with self._cursor() as cursor:
            cursor.execute(
                f"""WITH seed AS (
                    SELECT ST_Distance(location, {_POINT}) AS distance
                    FROM swarmauri_geo_points
                    ORDER BY location <-> {_POINT} LIMIT %s
                ), bound AS (SELECT max(distance) AS distance FROM seed)
                SELECT {_RECORD}, ST_Distance(location, {_POINT}) AS distance
                FROM swarmauri_geo_points CROSS JOIN bound
                WHERE ST_DWithin(location, {_POINT}, bound.distance + 0.000001)
                ORDER BY distance, id LIMIT %s""",
                (origin.longitude, origin.latitude) * 2
                + (limit,)
                + (origin.longitude, origin.latitude) * 2
                + (limit,),
            )
            return [GeoHit(_record(row), row[3]) for row in cursor.fetchall()]

    def within_radius(self, origin: GeoPoint, radius_m: float) -> list[GeoHit]:
        if not isfinite(radius_m) or radius_m < 0:
            raise ValueError("radius_m must be finite and non-negative")
        with self._cursor() as cursor:
            cursor.execute(
                f"SELECT {_RECORD}, "
                f"ST_Distance(location, {_POINT}) AS distance "
                "FROM swarmauri_geo_points "
                f"WHERE ST_DWithin(location, {_POINT}, %s) "
                "ORDER BY distance, id",
                (origin.longitude, origin.latitude) * 2 + (radius_m,),
            )
            return [
                GeoHit(_record(row), row[3])
                for row in cursor.fetchall()
                if row[3] <= radius_m
            ]

    def within_bbox(self, bounds: IGeoBounds) -> list[GeoRecord]:
        with self._cursor() as cursor:
            cursor.execute(
                f"SELECT {_RECORD} FROM swarmauri_geo_points "
                "WHERE ST_Y(location::geometry) BETWEEN %s AND %s ORDER BY id",
                (bounds.south, bounds.north),
            )
            records = [_record(row) for row in cursor.fetchall()]
        return [record for record in records if bounds.contains(record.point)]
