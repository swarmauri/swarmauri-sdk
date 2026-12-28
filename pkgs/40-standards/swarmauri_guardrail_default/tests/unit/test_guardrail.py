import pytest
from swarmauri_standard.records.guardrails import GuardrailContext
from swarmauri_guardrail_default import Guardrail


@pytest.mark.unit
def test_allowlist_round_trip():
    assert not Guardrail().evaluate(GuardrailContext("read"))
    guard = Guardrail(allowed_operations=["read"])
    restored = Guardrail.model_validate_json(guard.model_dump_json())
    assert restored.resource == "Guardrail"
    assert restored.evaluate(GuardrailContext("read"))
    assert not restored.evaluate(GuardrailContext("Read"))
    with pytest.raises(ValueError):
        Guardrail(allowed_operations="read")
