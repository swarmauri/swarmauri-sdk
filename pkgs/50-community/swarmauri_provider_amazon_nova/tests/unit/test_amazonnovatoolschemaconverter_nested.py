from types import SimpleNamespace
import pytest
from swarmauri_provider_amazon_nova.AmazonNovaToolSchemaConverter import (
    AmazonNovaToolSchemaConverter,
)


@pytest.mark.unit
def test_nested_schema():
    schema = {
        "type": "object",
        "properties": {"ids": {"type": "array", "items": {"enum": [1, 2]}}},
        "required": ["ids"],
    }
    result = AmazonNovaToolSchemaConverter().convert(
        SimpleNamespace(name="find", input_schema=schema)
    )
    assert (
        result.get("function", result).get(
            "parameters",
            result.get("toolSpec", {}).get("inputSchema", {}).get("json"),
        )
        == schema
    )
