from swarmauri_georecords_default import GeoPoint

item = GeoPoint(10, 180)
assert type(item)(**item.to_payload()) == item
