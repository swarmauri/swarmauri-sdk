from swarmauri_credentialprovider_gsvault import GSvaultCredentialProvider

component = GSvaultCredentialProvider()
assert component.type == "GSvaultCredentialProvider"
assert "client" not in component.model_dump()
