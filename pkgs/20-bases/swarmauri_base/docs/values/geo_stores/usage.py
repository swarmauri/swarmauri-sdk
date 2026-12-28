from swarmauri_base.geo_stores import GeoBounds, GeoHit, GeoPoint, GeoRecord

item = GeoPoint(10, 180)
bounds = GeoBounds(-20, 170, 20, -170)
record = GeoRecord("station", GeoPoint(10, 180))
hit = GeoHit(GeoRecord("station", GeoPoint(10, 180)), 0.0)
assert bounds.contains(item) and hit.record == record
assert type(item)(**item.to_payload()) == item
