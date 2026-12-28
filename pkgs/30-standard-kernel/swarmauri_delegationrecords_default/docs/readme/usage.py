from swarmauri_permission_default import Permission
from swarmauri_delegationrecords_default import DelegatedCredential, Grant

read = Permission("read", "doc:123", "acme")
grant = Grant(
    "g1", "review", "alice", "editor", "acme", (read,), 2000000000, 1
)
assert grant.remaining_depth == 1

credential = DelegatedCredential(grant, "example-only")
assert credential.grant == grant
assert Grant(**grant.to_payload()) == grant
assert grant.revised(revoked=True).revoked
assert not grant.revoked
