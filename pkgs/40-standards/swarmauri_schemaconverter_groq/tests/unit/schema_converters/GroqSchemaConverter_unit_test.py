import json
import logging
from typing import Any

import pytest

from swarmauri_schemaconverter_groq.GroqSchemaConverter import (
    GroqSchemaConverter as Schema,
)
from swarmauri_toolkit_default.Toolkit import Toolkit
from swarmauri_tool_addition.AdditionTool import AdditionTool
from swarmauri_parameter_default.Parameter import Parameter


@pytest.mark.unit
def test_ubc_resource():
    assert Schema().resource == "SchemaConverter"


@pytest.mark.unit
def test_ubc_type():
    schema = Schema()
    assert schema.type == "GroqSchemaConverter"


@pytest.mark.unit
def test_serialization():
    schema = Schema()
    assert schema.id == Schema.model_validate_json(schema.model_dump_json()).id


@pytest.mark.unit
def test_convert():
    toolkit = Toolkit()
    tool = AdditionTool()
    toolkit.add_tool(tool)
    result = [Schema().convert(toolkit.tools[tool]) for tool in toolkit.tools]
    logging.info(result)
    assert json.loads(json.dumps(result))


class ExplicitSchemaTool(AdditionTool):
    input_schema: dict[str, Any] | None = None


@pytest.mark.unit
@pytest.mark.parametrize("include_flat_parameters", [False, True])
def test_convert_preserves_explicit_schema(
    include_flat_parameters: bool,
) -> None:
    schema = {
        "type": "object",
        "properties": {
            "filters": {
                "type": "object",
                "properties": {
                    "tags": {"type": "array", "items": {"type": "string"}}
                },
                "required": ["tags"],
            }
        },
        "required": ["filters"],
        "additionalProperties": False,
    }
    tool = ExplicitSchemaTool(input_schema=schema)
    if not include_flat_parameters:
        tool.parameters = []
    before = tool.model_dump()
    assert Schema().convert(tool) == {
        "type": "function",
        "function": {
            "name": tool.name,
            "description": tool.description,
            "parameters": schema,
        },
    }
    assert tool.model_dump() == before


@pytest.mark.unit
@pytest.mark.parametrize("tool_class", [AdditionTool, ExplicitSchemaTool])
def test_convert_flat_parameters_fallback(
    tool_class: type[AdditionTool],
) -> None:
    tool = tool_class(
        parameters=[
            Parameter(
                name="mode",
                input_type="string",
                description="Search mode",
                enum=["fast", "full"],
                required=True,
            ),
            Parameter(
                name="query",
                input_type="string",
                description="Search query",
            ),
        ]
    )
    assert Schema().convert(tool) == {
        "type": "function",
        "function": {
            "name": tool.name,
            "description": tool.description,
            "parameters": {
                "type": "object",
                "properties": {
                    "mode": {
                        "type": "string",
                        "description": "Search mode",
                        "enum": ["fast", "full"],
                    },
                    "query": {
                        "type": "string",
                        "description": "Search query",
                    },
                },
                "required": ["mode"],
            },
        },
    }


@pytest.mark.unit
def test_convert_preserves_empty_explicit_schema() -> None:
    tool = ExplicitSchemaTool(input_schema={})
    assert Schema().convert(tool)["function"]["parameters"] == {}
