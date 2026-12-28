from swarmauri_poprecords_default import HttpParts

item = HttpParts("GET", "https://example.org", {})
assert type(item)(**item.to_payload()) == item
