from swarmauri_base.models import ModelCapabilities

item = ModelCapabilities(features={"tools"})
assert item.supports("tools")
