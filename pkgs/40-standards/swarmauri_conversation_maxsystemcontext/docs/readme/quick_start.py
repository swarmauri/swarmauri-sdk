from swarmauri_conversation_maxsystemcontext import (
    MaxSystemContextConversation,
)

item = MaxSystemContextConversation(max_size=8)
assert item.type == "MaxSystemContextConversation"
