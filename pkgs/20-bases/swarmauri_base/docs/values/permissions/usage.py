from swarmauri_base.permissions import AuthorizationDecision, Permission

read = Permission("read", "doc:123", "acme")
assert read.target == "doc:123"
assert not hasattr(read, "resource")

assert read.to_payload() == {
    "action": "read",
    "resource": "doc:123",
    "tenant": "acme",
}
assert Permission(**read.to_payload()) == read
decision = AuthorizationDecision(False, "Not granted")
assert not decision.allowed
