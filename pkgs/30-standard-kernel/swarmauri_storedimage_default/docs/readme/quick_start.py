from swarmauri_storedimage_default import StoredImage

item = StoredImage("example", b"abc", "image/png")
assert type(item)(**item.to_payload()) == item
