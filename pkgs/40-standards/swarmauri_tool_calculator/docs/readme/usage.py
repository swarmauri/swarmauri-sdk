from swarmauri_tool_calculator import CalculatorTool

item = CalculatorTool()
assert item.type == "CalculatorTool"
restored = type(item).model_validate_json(item.model_dump_json())
assert restored.id == item.id
