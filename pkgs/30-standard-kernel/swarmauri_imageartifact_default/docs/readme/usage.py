from swarmauri_imageartifact_default import ImageArtifact

item = ImageArtifact("example", "image/png", 3)
assert item.revised(model="local").model == "local"
assert type(item)(**item.to_payload()) == item
