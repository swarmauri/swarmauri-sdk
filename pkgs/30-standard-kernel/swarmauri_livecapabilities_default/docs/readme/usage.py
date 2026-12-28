from swarmauri_livecapabilities_default import LiveCapabilities

item = LiveCapabilities(features={"tools"}, session_features={"interruption"})
assert item.supports("interruption") and item.supports("tools")
encoded = item.model_dump_json()
restored = LiveCapabilities.model_validate_json(encoded)
assert restored == item
