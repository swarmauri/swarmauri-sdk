import os
from uuid import uuid4

import pytest
from swarmauri_georecords_default import GeoPoint, GeoRecord
from swarmauri_geostore_postgis import PostgisGeoStore


@pytest.fixture()
def store():
    dsn = os.environ.get("SWARMAURI_TEST_POSTGIS_DSN")
    if not dsn:
        pytest.skip(
            "Set SWARMAURI_TEST_POSTGIS_DSN for a disposable PostGIS database"
        )
    psycopg = pytest.importorskip("psycopg")
    from psycopg import sql

    schema = "geostore_test_" + uuid4().hex
    with psycopg.connect(dsn, autocommit=True) as connection:
        connection.execute(
            sql.SQL("CREATE SCHEMA {}").format(sql.Identifier(schema))
        )
        try:
            isolated = PostgisGeoStore(
                connect=lambda: psycopg.connect(
                    dsn, options=f"-c search_path={schema},public"
                )
            )
            isolated.initialize()
            yield isolated
        finally:
            connection.execute(
                sql.SQL("DROP SCHEMA {} CASCADE").format(
                    sql.Identifier(schema)
                )
            )


def test_postgis_point_queries(store):
    a = GeoRecord("test-antimeridian-a", GeoPoint(0, 179.9))
    b = GeoRecord("test-antimeridian-b", GeoPoint(0, -179.8))
    c = GeoRecord("test-antimeridian-c", a.point)
    for record in (a, b, c):
        store.put(record)
    assert store.get(a.id) == a
    origin = GeoPoint(0, -179.9)
    assert [hit.record for hit in store.nearest(origin, 2)] == [b, a]
    assert [hit.record for hit in store.nearest(origin, 10)] == [b, a, c]
    assert [hit.record for hit in store.within_radius(origin, 25_000)] == [
        b,
        a,
        c,
    ]
    assert store.within_radius(origin, 0) == []


def test_nearest_refines_the_spherical_seed(store):
    origin = GeoPoint(0, 179.8)
    east = GeoRecord("east", GeoPoint(0, -175.2))
    north = GeoRecord("north", GeoPoint(5.01, 179.8))
    store.put(east)
    store.put(north)
    # East is 5° away on a sphere. On WGS84 the northbound arc is shorter.
    assert store.nearest(origin, 1)[0].record == north
