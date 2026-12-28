import pytest
from swarmauri_standard.records.guardrails import GuardrailContext
from swarmauri_guardrail_toolargument import ToolArgumentGuardrail

policy = ToolArgumentGuardrail(allowed_values={"limit": [1, 2]})


@pytest.mark.unit
def test_accept_and_reject():
    assert policy.resource == "Guardrail"
    assert policy.type == "ToolArgumentGuardrail"
    assert policy.evaluate(
        GuardrailContext("tool.execute", input={"limit": 1})
    ).allowed
    assert not policy.evaluate(
        GuardrailContext("tool.execute", input={"limit": True})
    ).allowed


@pytest.mark.unit
def test_unbound_operation():
    assert not policy.evaluate(GuardrailContext("unbound")).allowed


@pytest.mark.unit
def test_unexpected_key():
    assert not policy.evaluate(
        GuardrailContext("tool.execute", input={"limit": 1, "extra": True})
    )
