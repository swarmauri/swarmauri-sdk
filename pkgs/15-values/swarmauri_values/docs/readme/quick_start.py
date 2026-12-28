from swarmauri_values.provenance import Artifact

original = Artifact(b"before", "image/png", "sample.png")
updated = original.revised(content=b"after")
assert original.content == b"before"
assert updated.content == b"after"
print(updated.name)
