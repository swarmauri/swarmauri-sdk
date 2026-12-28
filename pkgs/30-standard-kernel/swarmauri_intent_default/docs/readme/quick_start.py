from swarmauri_intent_default import Intent

item = Intent("read")
assert type(item)(**item.to_payload()) == item
