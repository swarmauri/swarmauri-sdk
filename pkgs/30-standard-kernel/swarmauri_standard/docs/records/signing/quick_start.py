from swarmauri_standard.records.signing import Signature

item = Signature("demo", 1, "jws", "detached", "example", b"artifact")
assert type(item)(**item.to_payload()) == item
