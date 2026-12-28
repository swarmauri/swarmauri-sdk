from swarmauri_tool_addition import AdditionTool

item = AdditionTool()
assert item.type == "AdditionTool"
restored = type(item).model_validate_json(item.model_dump_json())
assert restored.id == item.id
