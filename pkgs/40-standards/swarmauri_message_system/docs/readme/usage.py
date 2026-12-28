from swarmauri_message_system import SystemMessage

item = SystemMessage(content="Reply briefly.")
assert item.type == "SystemMessage"
restored = type(item).model_validate_json(item.model_dump_json())
assert restored.id == item.id
