from swarmauri_conversation_sessioncache import SessionCacheConversation

item = SessionCacheConversation(max_size=8)
assert item.type == "SessionCacheConversation"
restored = type(item).model_validate_json(item.model_dump_json())
assert restored.id == item.id
