from swarmauri_base.conversations import CompactionPlan

item = CompactionPlan((), None, 0, 0)
assert item.older_messages == ()
assert type(item)(**item.to_payload()) == item
