from typing import Any, Dict, Literal

from swarmauri_base.ComponentBase import ComponentBase, SubclassUnion
from swarmauri_base.schema_converters.SchemaConverterBase import (
    SchemaConverterBase,
)
from swarmauri_base.tools.ToolBase import ToolBase


@ComponentBase.register_type(SchemaConverterBase, "OpenAISchemaConverter")
class OpenAISchemaConverter(SchemaConverterBase):
    type: Literal["OpenAISchemaConverter"] = "OpenAISchemaConverter"

    def convert(self, tool: SubclassUnion[ToolBase]) -> Dict[str, Any]:
        input_schema = getattr(tool, "input_schema", None)
        if input_schema is not None:
            return {
                "type": "function",
                "function": {
                    "name": tool.name,
                    "description": tool.description,
                    "parameters": input_schema,
                },
            }

        properties = {}
        required = []

        for param in tool.parameters:
            properties[param.name] = {
                "type": param.input_type,
                "description": param.description,
            }
            if param.enum:
                properties[param.name]["enum"] = param.enum
            if param.input_type == "array":
                properties[param.name]["items"] = param.items or {}

            if param.required:
                required.append(param.name)

        return {
            "type": "function",
            "function": {
                "name": tool.name,
                "description": tool.description,
                "parameters": {
                    "type": "object",
                    "properties": properties,
                    "required": required,
                },
            },
        }
