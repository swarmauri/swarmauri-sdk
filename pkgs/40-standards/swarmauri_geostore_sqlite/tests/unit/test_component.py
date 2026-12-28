from swarmauri_georecords_default import GeoBounds, GeoPoint, GeoRecord
from swarmauri_geostore_sqlite import SqliteGeoStore
from swarmauri_metric_wgs84 import WGS84GeodesicMetric


def test_sqlite_queries_on_reopen(tmp_path):
    path = tmp_path / "places.db"
    store = SqliteGeoStore(path=path)
    origin = GeoPoint(2, -179.9)
    points = [
        GeoRecord("west", GeoPoint(2, 179.8)),
        GeoRecord("east", GeoPoint(2, -179)),
        GeoRecord("same", origin),
        GeoRecord("far", GeoPoint(45, 45)),
    ]
    for point in points:
        store.put(point)
    reopened = SqliteGeoStore(path=path)
    metric = WGS84GeodesicMetric()
    expected = sorted(
        points,
        key=lambda record: (metric.distance(origin, record.point), record.id),
    )
    assert [hit.record for hit in reopened.nearest(origin, 10)] == expected
    assert [
        hit.record for hit in reopened.within_radius(origin, 1_000_000)
    ] == expected[:-1]
    assert [
        record.id
        for record in reopened.within_bbox(GeoBounds(-10, 175, 10, -175))
    ] == ["east", "same", "west"]
