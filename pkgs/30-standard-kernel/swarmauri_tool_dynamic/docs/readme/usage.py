from swarmauri_tool_dynamic import build_tool_from_spec

item = build_tool_from_spec(
    {
        "type": "Double",
        "name": "double",
        "description": "Double a number",
        "parameters": [
            {
                "name": "x",
                "input_type": "number",
                "description": "Value",
                "required": True,
            }
        ],
        "__call__": "x * 2",
    }
)
assert item(x=3) == 6
restored = type(item).model_validate_json(item.model_dump_json())
assert restored.model_dump() == item.model_dump()
