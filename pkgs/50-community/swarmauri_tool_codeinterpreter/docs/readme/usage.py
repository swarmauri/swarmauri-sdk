from swarmauri_tool_codeinterpreter import CodeInterpreterTool

item = CodeInterpreterTool()
assert item.type == "CodeInterpreterTool"
restored = type(item).model_validate_json(item.model_dump_json())
assert restored.id == item.id
