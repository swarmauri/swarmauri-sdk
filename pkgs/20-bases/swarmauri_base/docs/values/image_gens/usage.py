from swarmauri_base.image_gens import ImageArtifact

item = ImageArtifact("example", "image/png", 3)
assert item.revised(model="local").model == "local"
assert type(item)(**item.to_payload()) == item
