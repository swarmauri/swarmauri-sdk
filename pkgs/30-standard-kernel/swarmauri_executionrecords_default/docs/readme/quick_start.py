from swarmauri_executionrecords_default import ExecutionSnapshot

item = ExecutionSnapshot("run", "task", "local")
assert type(item)(**item.to_payload()) == item
