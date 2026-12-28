from swarmauri_base.run_stores import RunCheckpoint

item = RunCheckpoint("run", 0, "pending")
assert type(item)(**item.to_payload()) == item
