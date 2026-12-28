import pytest
from swarmauri_standard.records.guardrails import GuardrailContext
from swarmauri_guardrail_schema import SchemaGuardrail

pytestmark = pytest.mark.unit


def test_round_trip_and_boundary():
    policy = SchemaGuardrail(json_schema={"type": "integer"})
    restored = SchemaGuardrail.model_validate_json(policy.model_dump_json())
    assert restored.resource == "Guardrail"
    assert restored.evaluate(GuardrailContext("tool.execute", input=3))
    assert not restored.evaluate(
        GuardrailContext("tool.execute", input="three")
    )


def test_schema_and_output():
    with pytest.raises(ValueError):
        SchemaGuardrail(json_schema={"type": "unknown"})
    policy = SchemaGuardrail(
        json_schema={"type": "object", "required": ["ok"]}, target="output"
    )
    assert not policy.evaluate(
        GuardrailContext("predict", input={"ok": 1}, output={})
    )
    assert policy.evaluate(GuardrailContext("predict", output={"ok": True}))
    missing = SchemaGuardrail(json_schema={"$ref": "urn:missing"})
    assert not missing.evaluate(GuardrailContext("predict", input=1))
