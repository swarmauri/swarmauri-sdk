from importlib.metadata import distribution

from swarmauri_agent_simpleconversation import SimpleConversationAgent

entries = distribution("swarmauri_agent_simpleconversation").entry_points
entry = next(
    item for item in entries if item.name == "SimpleConversationAgent"
)
assert entry.load() is SimpleConversationAgent
