from swarmauri_message_agent import AgentMessage, UsageData

item = AgentMessage(content="Ready", usage=UsageData(total_tokens=3))
assert item.role == "assistant" and item.usage.total_tokens == 3
restored = type(item).model_validate_json(item.model_dump_json())
assert restored.model_dump() == item.model_dump()
