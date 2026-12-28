from swarmauri_base.delegation import Grant
from swarmauri_base.permissions import Permission

read = Permission("read", "doc:123", "acme")
grant = Grant(
    "g1", "review", "alice", "editor", "acme", (read,), 2000000000, 1
)
assert grant.remaining_depth == 1
