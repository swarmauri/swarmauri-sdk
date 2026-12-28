from swarmauri_permission_default import Permission
from swarmauri_taskrecord_default import TaskRecord

read = Permission("read", "doc:123", "acme")
task = TaskRecord("review", "alice", "acme", (read,), 2000000000)
assert task.status == "active"

paused = task.revised(status="paused")
assert task.status == "active"
assert TaskRecord(**paused.to_payload()) == paused
