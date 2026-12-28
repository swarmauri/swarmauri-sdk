from swarmauri_tooldefinition_default import ToolDefinition

item = ToolDefinition("lookup", "local/lookup")
assert item.input_schema["type"] == "object"
assert type(item)(**item.to_payload()) == item
