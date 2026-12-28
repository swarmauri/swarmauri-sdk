from swarmauri_permission_default import AuthorizationDecision, Permission

read = Permission("read", "doc:123", "acme")
assert read.target == "doc:123"
assert read.resource == "Permission"

assert read.to_payload() == {
    "action": "read",
    "resource": "doc:123",
    "tenant": "acme",
}
assert Permission(**read.to_payload()) == read
decision = AuthorizationDecision(False, "Not granted")
assert not decision.allowed
