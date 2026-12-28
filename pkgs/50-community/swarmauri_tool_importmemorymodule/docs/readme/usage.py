from swarmauri_tool_importmemorymodule import ImportMemoryModuleTool

item = ImportMemoryModuleTool()
assert item.type == "ImportMemoryModuleTool"
restored = type(item).model_validate_json(item.model_dump_json())
assert restored.id == item.id
