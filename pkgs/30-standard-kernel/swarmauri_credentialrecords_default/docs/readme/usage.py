from swarmauri_credentialrecords_default import CredentialRef

item = CredentialRef("service", 1)
assert item.revision == 1
restored = CredentialRef(**item.to_payload())
assert restored == item
