from swarmauri_base.permissions import Permission
from swarmauri_base.tasks import TaskRecord

read = Permission("read", "doc:123", "acme")
task = TaskRecord("review", "alice", "acme", (read,), 2000000000)
assert task.status == "active"
