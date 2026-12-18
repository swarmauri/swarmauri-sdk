from swarmauri_signing_cryptwalk import CryptwalkSigning

component = CryptwalkSigning()
assert component.type == "CryptwalkSigning"
assert "client" not in component.model_dump()
