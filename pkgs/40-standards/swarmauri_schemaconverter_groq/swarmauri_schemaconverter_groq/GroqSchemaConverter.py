from typing import Any, Dict, Literal

from swarmauri_base.ComponentBase import ComponentBase, SubclassUnion
from swarmauri_base.schema_converters.SchemaConverterBase import (
    SchemaConverterBase,
)
from swarmauri_base.tools.ToolBase import ToolBase


@ComponentBase.register_type(SchemaConverterBase, "GroqSchemaConverter")
class GroqSchemaConverter(SchemaConverterBase):
    type: Literal["GroqSchemaConverter"] = "GroqSchemaConverter"

    def convert(self, tool: SubclassUnion[ToolBase]) -> Dict[str, Any]:
        """Convert a tool, preferring its explicit input schema."""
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

            if param.required:
                required.append(param.name)

        function = {
            "type": "function",
            "function": {
                "name": tool.name,
                "description": tool.description,
                "parameters": {
                    "type": "object",
                    "properties": properties,
                },
            },
        }
        if required:
            function["function"]["parameters"]["required"] = required

        return function
