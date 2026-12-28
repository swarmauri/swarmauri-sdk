from swarmauri_base.intents import Intent

item = Intent("read")
assert type(item)(**item.to_payload()) == item
