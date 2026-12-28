from swarmauri_base.invocations import InvocationContext

item = InvocationContext("alice", "task")
assert type(item)(**item.to_payload()) == item
