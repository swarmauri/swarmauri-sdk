from typing import Any


class QwenToolSchemaConverter:
    def convert(self, tool: Any) -> dict[str, Any]:
        schema = getattr(tool, "input_schema", None)
        return {
            "type": "function",
            "name": tool.name,
            "parameters": schema
            if isinstance(schema, dict)
            else {"type": "object", "properties": {}},
        }
