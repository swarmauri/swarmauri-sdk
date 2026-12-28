from swarmauri_base.credential_use import CredentialRef

item = CredentialRef("service", 1)
assert item.revision == 1
