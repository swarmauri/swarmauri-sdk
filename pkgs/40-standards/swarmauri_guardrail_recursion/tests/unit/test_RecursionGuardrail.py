import pytest
from swarmauri_standard.records.guardrails import GuardrailContext
from swarmauri_guardrail_recursion import RecursionGuardrail

policy = RecursionGuardrail(max_depth=2)


@pytest.mark.unit
def test_accept_and_reject():
    assert policy.resource == "Guardrail"
    assert policy.type == "RecursionGuardrail"
    assert policy.evaluate(
        GuardrailContext("delegate", metadata={"recursion_depth": 2})
    ).allowed
    assert not policy.evaluate(
        GuardrailContext("delegate", metadata={"recursion_depth": 3})
    ).allowed


@pytest.mark.unit
def test_unbound_operation():
    assert not policy.evaluate(GuardrailContext("unbound")).allowed
