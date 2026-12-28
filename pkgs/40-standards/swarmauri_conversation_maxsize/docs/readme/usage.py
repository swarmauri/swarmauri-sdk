from swarmauri_conversation_maxsize import MaxSizeConversation

item = MaxSizeConversation(max_size=8)
assert item.type == "MaxSizeConversation"
restored = type(item).model_validate_json(item.model_dump_json())
assert restored.id == item.id
