import pytest
from swarmauri_standard.records.guardrails import GuardrailContext
from swarmauri_guardrail_pii import PIIGuardrail

policy = PIIGuardrail()


@pytest.mark.unit
def test_accept_and_reject():
    assert policy.resource == "Guardrail"
    assert policy.type == "PIIGuardrail"
    assert policy.evaluate(GuardrailContext("predict", input="Hello")).allowed
    assert not policy.evaluate(
        GuardrailContext("predict", output={"text": "user@example.org"})
    ).allowed


@pytest.mark.unit
def test_unbound_operation():
    assert not policy.evaluate(GuardrailContext("unbound")).allowed


@pytest.mark.parametrize("text", ["123-45-6789", "(202) 555-0110"])
@pytest.mark.unit
def test_nested_redaction(text):
    result = policy.evaluate(
        GuardrailContext("predict", output=[{"text": text}])
    )
    assert not result and text not in str(result)
