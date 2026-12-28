from typing import Any


class GeminiToolSchemaConverter:
    def convert(self, tool: Any) -> dict[str, Any]:
        parameters = getattr(tool, "parameters", [])
        properties = {
            parameter.name: {
                "type": getattr(parameter, "type", "string"),
                "description": getattr(parameter, "description", None),
            }
            for parameter in parameters
        }
        required = [
            parameter.name
            for parameter in parameters
            if getattr(parameter, "required", False)
        ]
        schema = getattr(tool, "input_schema", None)
        return {
            "name": tool.name,
            "description": getattr(tool, "description", None),
            "parameters": schema
            if isinstance(schema, dict)
            else {
                "type": "object",
                "properties": properties,
                "required": required,
            },
        }
