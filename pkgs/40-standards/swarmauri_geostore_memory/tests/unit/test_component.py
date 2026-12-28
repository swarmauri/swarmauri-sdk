from swarmauri_georecords_default import GeoBounds, GeoPoint, GeoRecord
from swarmauri_geostore_memory import MemoryGeoStore


def test_query_boundary_ties_and_crossing():
    store = MemoryGeoStore()
    center = GeoPoint(0, 180)
    for key, position in [
        ("b", center),
        ("a", center),
        ("east", GeoPoint(0, -179)),
    ]:
        store.put(GeoRecord(key, position))
    assert [h.record.id for h in store.within_radius(center, 0)] == ["a", "b"]
    assert [h.record.id for h in store.nearest(center, 1)] == ["a"]
    assert [r.id for r in store.within_bbox(GeoBounds(-1, 179, 1, -179))] == [
        "a",
        "b",
        "east",
    ]
    assert store.within_bbox(GeoBounds(-1, 179, 1, 180)) == [
        GeoRecord("a", center),
        GeoRecord("b", center),
    ]
    store.delete("a")
    store.delete("a")
    assert store.get("a") is None
