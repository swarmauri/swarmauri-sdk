from swarmauri_authenticator_tba import TbaAuthenticator

component = TbaAuthenticator()
assert component.type == "TbaAuthenticator"
assert "client" not in component.model_dump()
