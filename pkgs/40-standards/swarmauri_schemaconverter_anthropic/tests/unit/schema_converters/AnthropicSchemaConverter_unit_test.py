import json
import logging

import pytest

from swarmauri_schemaconverter_anthropic.AnthropicSchemaConverter import (
    AnthropicSchemaConverter as Schema,
)
from swarmauri_standard.toolkits.Toolkit import Toolkit
from swarmauri_standard.tools.AdditionTool import AdditionTool
from swarmauri_standard.tools.Parameter import Parameter


@pytest.mark.unit
def test_ubc_resource():
    assert Schema().resource == "SchemaConverter"


@pytest.mark.unit
def test_ubc_type():
    schema = Schema()
    assert schema.type == "AnthropicSchemaConverter"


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


@pytest.mark.unit
def test_convert_preserves_explicit_json_schema():
    class SchemaTool(AdditionTool):
        input_schema: dict

    schema = {
        "type": "object",
        "properties": {
            "values": {"type": "array", "items": {"type": "integer"}}
        },
        "required": ["values"],
        "additionalProperties": False,
    }
    tool = SchemaTool(input_schema=schema)
    before = tool.model_dump()
    result = Schema().convert(tool)
    assert result["input_schema"] == schema
    assert tool.model_dump() == before


@pytest.mark.unit
def test_convert_preserves_parameter_enum_and_array_items() -> None:
    tool = AdditionTool(
        parameters=[
            Parameter(
                name="mode",
                description="Search mode",
                input_type="string",
                enum=["fast", "full"],
                required=True,
            ),
            Parameter(
                name="tags",
                description="Tags to match",
                input_type="array",
                items={"type": "string"},
            ),
            Parameter(
                name="query",
                description="Search query",
                input_type="string",
            ),
            Parameter(
                name="values",
                description="Unconstrained array",
                input_type="array",
            ),
        ]
    )
    before = tool.model_dump()
    assert Schema().convert(tool) == {
        "name": tool.name,
        "description": tool.description,
        "input_schema": {
            "type": "object",
            "properties": {
                "mode": {
                    "type": "string",
                    "description": "Search mode",
                    "enum": ["fast", "full"],
                },
                "tags": {
                    "type": "array",
                    "description": "Tags to match",
                    "items": {"type": "string"},
                },
                "query": {
                    "type": "string",
                    "description": "Search query",
                },
                "values": {
                    "type": "array",
                    "description": "Unconstrained array",
                    "items": {},
                },
            },
            "required": ["mode"],
        },
    }
    assert tool.model_dump() == before
