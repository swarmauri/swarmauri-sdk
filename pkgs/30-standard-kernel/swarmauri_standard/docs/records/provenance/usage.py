from swarmauri_standard.records.provenance import Artifact

item = Artifact(b"hello", "text/plain", "note.txt")
assert item.media_type == "text/plain"
restored = Artifact(**item.to_payload())
assert restored == item
