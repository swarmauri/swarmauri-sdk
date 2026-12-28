from swarmauri_conversation_default import Conversation

item = Conversation()
assert item.type == "Conversation"
restored = type(item).model_validate_json(item.model_dump_json())
assert restored.id == item.id
