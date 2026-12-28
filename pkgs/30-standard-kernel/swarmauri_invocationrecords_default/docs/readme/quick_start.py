from swarmauri_invocationrecords_default import InvocationContext

item = InvocationContext("alice", "task")
assert type(item)(**item.to_payload()) == item
