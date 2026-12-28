from swarmauri_base.image_gens import ImageArtifact

item = ImageArtifact("example", "image/png", 3)
assert type(item)(**item.to_payload()) == item
