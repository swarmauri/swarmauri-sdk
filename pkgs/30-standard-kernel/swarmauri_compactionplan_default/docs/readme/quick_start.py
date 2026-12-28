from swarmauri_compactionplan_default import CompactionPlan

item = CompactionPlan((), None, 0, 0)
assert type(item)(**item.to_payload()) == item
