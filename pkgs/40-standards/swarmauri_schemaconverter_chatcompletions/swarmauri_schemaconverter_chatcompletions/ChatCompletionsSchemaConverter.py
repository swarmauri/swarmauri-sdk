"""Wrap a function definition for Chat Completions."""

from typing import Any, Literal
from swarmauri_base.ComponentBase import ComponentBase
from swarmauri_base.schema_converters.SchemaConverterBase import (
    SchemaConverterBase,
)
from swarmauri_core.tools.ITool import ITool
from swarmauri_schemaconverter_tool import ToolSchemaConverter


@ComponentBase.register_type(
    SchemaConverterBase, "ChatCompletionsSchemaConverter"
)
class ChatCompletionsSchemaConverter(SchemaConverterBase):
    type: Literal["ChatCompletionsSchemaConverter"] = (
        "ChatCompletionsSchemaConverter"
    )

    def convert(self, tool: ITool) -> dict[str, Any]:
        return {
            "type": "function",
            "function": ToolSchemaConverter().convert(tool),
        }
