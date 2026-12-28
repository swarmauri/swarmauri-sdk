from typing import Any


class AmazonNovaToolSchemaConverter:
    def convert(self, tool: Any) -> dict[str, Any]:
        schema = getattr(tool, "input_schema", None)
        return {
            "toolSpec": {
                "name": tool.name,
                "description": getattr(tool, "description", ""),
                "inputSchema": {
                    "json": schema
                    if isinstance(schema, dict)
                    else {"type": "object", "properties": {}}
                },
            }
        }
