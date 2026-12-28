from swarmauri_tooldefinition_default import ToolDefinition

item = ToolDefinition("lookup", "local/lookup")
assert type(item)(**item.to_payload()) == item
