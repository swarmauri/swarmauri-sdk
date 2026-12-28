from swarmauri_base.geo_stores import GeoPoint

item = GeoPoint(10, 180)
assert type(item)(**item.to_payload()) == item
