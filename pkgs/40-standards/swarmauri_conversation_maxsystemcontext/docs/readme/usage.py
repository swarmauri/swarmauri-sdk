from swarmauri_conversation_maxsystemcontext import (
    MaxSystemContextConversation,
)

item = MaxSystemContextConversation(max_size=8)
assert item.type == "MaxSystemContextConversation"
restored = type(item).model_validate_json(item.model_dump_json())
assert restored.id == item.id
