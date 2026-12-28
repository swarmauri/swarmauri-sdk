from swarmauri_modelcapabilities_default import ModelCapabilities

item = ModelCapabilities(features={"tools"})
assert item.supports("tools")
encoded = item.model_dump_json()
restored = ModelCapabilities.model_validate_json(encoded)
assert restored == item
