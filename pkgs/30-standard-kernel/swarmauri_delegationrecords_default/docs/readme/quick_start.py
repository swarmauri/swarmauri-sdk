from swarmauri_permission_default import Permission
from swarmauri_delegationrecords_default import Grant

read = Permission("read", "doc:123", "acme")
grant = Grant(
    "g1", "review", "alice", "editor", "acme", (read,), 2000000000, 1
)
assert grant.remaining_depth == 1
