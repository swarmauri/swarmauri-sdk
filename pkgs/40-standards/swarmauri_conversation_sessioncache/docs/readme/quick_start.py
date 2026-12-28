from swarmauri_conversation_sessioncache import SessionCacheConversation

item = SessionCacheConversation(max_size=8)
assert item.type == "SessionCacheConversation"
