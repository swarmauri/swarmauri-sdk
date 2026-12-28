from copy import deepcopy
from abc import abstractmethod
from typing import Any, Literal

from pydantic import ConfigDict, Field
from swarmauri_core.schema_converters.ISchemaConvert import ISchemaConvert
from swarmauri_core.tools.ITool import ITool

from swarmauri_base.ComponentBase import ComponentBase, ResourceTypes


@ComponentBase.register_model()
class SchemaConverterBase(ISchemaConvert, ComponentBase):
    model_config = ConfigDict(extra="forbid", arbitrary_types_allowed=True)
    resource: str | None = Field(
        default=ResourceTypes.SCHEMA_CONVERTER.value, frozen=True
    )
    type: Literal["SchemaConverterBase"] = "SchemaConverterBase"

    @abstractmethod
    def convert(self, tool: ITool) -> dict[str, Any]:
        raise NotImplementedError(
            "Subclasses must implement the convert method."
        )

    @staticmethod
    def function_definition(tool: ITool) -> dict[str, Any]:
        """Preserve an explicit schema or derive one from tool parameters."""
        schema = getattr(tool, "input_schema", None)
        if schema is None:
            properties = {}
            required = []
            for param in tool.parameters:
                field = {
                    "type": param.input_type,
                    "description": param.description,
                }
                if param.enum:
                    field["enum"] = param.enum
                if param.input_type == "array":
                    field["items"] = param.items or {}
                properties[param.name] = field
                if param.required:
                    required.append(param.name)
            schema = {
                "type": "object",
                "properties": properties,
                "required": required,
            }
        return {
            "name": tool.name,
            "description": tool.description,
            "parameters": deepcopy(schema),
        }
