from swarmauri_imageartifact_default import ImageArtifact

item = ImageArtifact("example", "image/png", 3)
assert type(item)(**item.to_payload()) == item
