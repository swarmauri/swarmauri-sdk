from swarmauri_runcheckpoint_default import RunCheckpoint

item = RunCheckpoint("run", 0, "pending")
assert type(item)(**item.to_payload()) == item
