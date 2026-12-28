import pytest
from swarmauri_standard.records.guardrails import GuardrailContext
from swarmauri_guardrail_progress import ProgressGuardrail

policy = ProgressGuardrail(max_stalled_steps=3)


@pytest.mark.unit
def test_accept_and_reject():
    assert policy.resource == "Guardrail"
    assert policy.type == "ProgressGuardrail"
    assert policy.evaluate(
        GuardrailContext("agent.step", metadata={"steps_without_progress": 2})
    ).allowed
    assert not policy.evaluate(
        GuardrailContext("agent.step", metadata={"steps_without_progress": 3})
    ).allowed


@pytest.mark.unit
def test_unbound_operation():
    assert not policy.evaluate(GuardrailContext("unbound")).allowed
