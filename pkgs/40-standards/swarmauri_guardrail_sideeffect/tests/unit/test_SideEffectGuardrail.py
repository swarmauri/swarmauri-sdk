import pytest
from swarmauri_standard.records.guardrails import GuardrailContext
from swarmauri_guardrail_sideeffect import SideEffectGuardrail

policy = SideEffectGuardrail(allowed_effects=["read"])


@pytest.mark.unit
def test_accept_and_reject():
    assert policy.resource == "Guardrail"
    assert policy.type == "SideEffectGuardrail"
    assert policy.evaluate(
        GuardrailContext("run", metadata={"side_effect": "read"})
    ).allowed
    assert not policy.evaluate(
        GuardrailContext("run", metadata={"side_effect": "write"})
    ).allowed


@pytest.mark.unit
def test_unbound_operation():
    assert not policy.evaluate(GuardrailContext("unbound")).allowed
