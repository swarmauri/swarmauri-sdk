from swarmauri_crypto_cryptwalk import CryptwalkCrypto

component = CryptwalkCrypto()
assert component.type == "CryptwalkCrypto"
assert "client" not in component.model_dump()
