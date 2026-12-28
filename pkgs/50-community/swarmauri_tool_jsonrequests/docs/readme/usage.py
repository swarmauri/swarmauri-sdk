from swarmauri_tool_jsonrequests import JSONRequestsTool

item = JSONRequestsTool()
assert item.type == "JSONRequestsTool"
restored = type(item).model_validate_json(item.model_dump_json())
assert restored.id == item.id
