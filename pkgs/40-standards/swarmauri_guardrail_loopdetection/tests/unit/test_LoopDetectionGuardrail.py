import pytest
from swarmauri_standard.records.guardrails import GuardrailContext
from swarmauri_guardrail_loopdetection import LoopDetectionGuardrail

policy = LoopDetectionGuardrail(max_repetitions=2)


@pytest.mark.unit
def test_accept_and_reject():
    assert policy.resource == "Guardrail"
    assert policy.type == "LoopDetectionGuardrail"
    assert policy.evaluate(
        GuardrailContext("agent.step", input=["a", "b"])
    ).allowed
    assert not policy.evaluate(
        GuardrailContext("agent.step", input=["a", "b", "a", "b"])
    ).allowed


@pytest.mark.unit
def test_unbound_operation():
    assert not policy.evaluate(GuardrailContext("unbound")).allowed
