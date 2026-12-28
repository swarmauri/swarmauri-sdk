from swarmauri_toolkit_default import Toolkit

item = Toolkit()
assert item.type == "Toolkit"
restored = type(item).model_validate_json(item.model_dump_json())
assert restored.id == item.id
