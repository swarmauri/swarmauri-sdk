from swarmauri_provenancerecords_default import Artifact

item = Artifact(b"hello", "text/plain", "note.txt")
assert item.media_type == "text/plain"
restored = Artifact(**item.to_payload())
assert restored == item
