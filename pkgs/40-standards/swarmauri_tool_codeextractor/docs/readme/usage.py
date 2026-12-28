from swarmauri_tool_codeextractor import CodeExtractorTool

item = CodeExtractorTool()
assert item.type == "CodeExtractorTool"
restored = type(item).model_validate_json(item.model_dump_json())
assert restored.id == item.id
