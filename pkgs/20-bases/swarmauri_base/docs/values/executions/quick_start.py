from swarmauri_base.executions import ExecutionSnapshot

item = ExecutionSnapshot("run", "task", "local")
assert type(item)(**item.to_payload()) == item
