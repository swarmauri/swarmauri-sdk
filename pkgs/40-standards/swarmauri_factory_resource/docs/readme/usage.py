from swarmauri_factory_resource import Factory

item = Factory()
assert item.type == "Factory"
restored = type(item).model_validate_json(item.model_dump_json())
assert restored.id == item.id
