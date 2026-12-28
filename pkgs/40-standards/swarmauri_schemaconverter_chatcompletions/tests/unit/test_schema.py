from types import SimpleNamespace
from swarmauri_schemaconverter_chatcompletions import (
    ChatCompletionsSchemaConverter,
)


def convert(tool):
    result = ChatCompletionsSchemaConverter().convert(tool)
    return result["function"]


def test_preserves_input():
    schema = {
        "type": "object",
        "properties": {"id": {"type": "integer"}},
        "additionalProperties": False,
    }
    tool = SimpleNamespace(
        name="read", description="read", input_schema=schema
    )
    result = convert(tool)
    assert result["parameters"] == schema
    result["parameters"]["properties"].clear()
    assert "id" in schema["properties"]


def test_array_and_enum():
    param = SimpleNamespace(
        name="ids",
        input_type="array",
        description="keys",
        enum=[["a"]],
        items={"type": "string"},
        required=True,
    )
    params = convert(
        SimpleNamespace(name="read", description="lookup", parameters=[param])
    )["parameters"]
    assert params["required"] == ["ids"]
    assert params["properties"]["ids"]["items"] == param.items
    assert params["properties"]["ids"]["enum"] == param.enum
