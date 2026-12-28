from swarmauri_storedimage_default import StoredImage

item = StoredImage("example", b"abc", "image/png")
assert len(item.sha256) == 64
assert type(item)(**item.to_payload()) == item
