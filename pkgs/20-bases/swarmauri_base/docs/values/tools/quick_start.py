from swarmauri_base.tools import ToolDefinition

item = ToolDefinition("lookup", "local/lookup")
assert type(item)(**item.to_payload()) == item
