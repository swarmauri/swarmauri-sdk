from swarmauri_tool_temperatureconverter import TemperatureConverterTool

item = TemperatureConverterTool()
assert item.type == "TemperatureConverterTool"
restored = type(item).model_validate_json(item.model_dump_json())
assert restored.id == item.id
