from swarmauri_permission_default import Permission

read = Permission("read", "doc:123", "acme")
assert read.target == "doc:123"
assert read.resource == "Permission"
