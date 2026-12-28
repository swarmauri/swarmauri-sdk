from swarmauri_base.pop import HttpParts

item = HttpParts("GET", "https://example.org", {})
assert type(item)(**item.to_payload()) == item
