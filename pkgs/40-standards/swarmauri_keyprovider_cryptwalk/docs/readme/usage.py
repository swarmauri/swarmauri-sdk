from swarmauri_keyprovider_cryptwalk import CryptwalkKeyProvider

component = CryptwalkKeyProvider()
assert component.type == "CryptwalkKeyProvider"
assert "client" not in component.model_dump()
