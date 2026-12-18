from swarmauri_credentialbroker_gsvault import GSvaultCredentialBroker

component = GSvaultCredentialBroker()
assert component.type == "GSvaultCredentialBroker"
assert "client" not in component.model_dump()
