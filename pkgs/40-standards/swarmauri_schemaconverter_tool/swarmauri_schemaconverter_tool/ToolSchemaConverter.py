"""Produce a function definition without a provider envelope."""

from typing import Any, Literal

from swarmauri_base.ComponentBase import ComponentBase
from swarmauri_base.schema_converters.SchemaConverterBase import (
    SchemaConverterBase,
)
from swarmauri_core.tools.ITool import ITool


@ComponentBase.register_type(SchemaConverterBase, "ToolSchemaConverter")
class ToolSchemaConverter(SchemaConverterBase):
    type: Literal["ToolSchemaConverter"] = "ToolSchemaConverter"

    def convert(self, tool: ITool) -> dict[str, Any]:
        return self.function_definition(tool)
