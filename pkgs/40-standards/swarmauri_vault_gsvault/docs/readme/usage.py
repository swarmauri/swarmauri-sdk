from swarmauri_vault_gsvault import GSvaultVault

component = GSvaultVault()
assert component.type == "GSvaultVault"
assert "client" not in component.model_dump()
