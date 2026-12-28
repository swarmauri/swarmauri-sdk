from swarmauri_base.permissions import Permission

read = Permission("read", "doc:123", "acme")
assert read.target == "doc:123"
assert not hasattr(read, "resource")
