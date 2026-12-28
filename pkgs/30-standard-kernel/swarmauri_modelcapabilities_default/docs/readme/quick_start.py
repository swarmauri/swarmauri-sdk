from swarmauri_modelcapabilities_default import ModelCapabilities

item = ModelCapabilities(features={"tools"})
assert item.supports("tools")
