from swarmauri_tool_dynamic import build_tool_from_spec

item = build_tool_from_spec(
    {
        "type": "ExpressionTool",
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
