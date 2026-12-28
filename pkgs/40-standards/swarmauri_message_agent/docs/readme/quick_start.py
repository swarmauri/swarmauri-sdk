from swarmauri_message_agent import AgentMessage, UsageData

item = AgentMessage(content="Ready", usage=UsageData(total_tokens=3))
assert item.role == "assistant" and item.usage.total_tokens == 3
