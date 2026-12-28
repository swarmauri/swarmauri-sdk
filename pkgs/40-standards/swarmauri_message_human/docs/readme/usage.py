from swarmauri_message_human import HumanMessage

item = HumanMessage(content="Hello")
assert item.type == "HumanMessage"
restored = type(item).model_validate_json(item.model_dump_json())
assert restored.id == item.id
