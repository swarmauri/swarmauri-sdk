from swarmauri_georecords_default import GeoPoint, GeoBounds, GeoRecord, GeoHit

item = GeoPoint(10, 180)
bounds = GeoBounds(-20, 170, 20, -170)
record = GeoRecord("station", GeoPoint(10, 180))
hit = GeoHit(GeoRecord("station", GeoPoint(10, 180)), 0.0)
assert bounds.contains(item) and hit.record == record
assert type(item)(**item.to_payload()) == item
