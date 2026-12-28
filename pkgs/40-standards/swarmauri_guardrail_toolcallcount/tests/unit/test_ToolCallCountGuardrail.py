import pytest
from swarmauri_standard.records.guardrails import GuardrailContext
from swarmauri_guardrail_toolcallcount import ToolCallCountGuardrail

policy = ToolCallCountGuardrail(max_calls=2)


@pytest.mark.unit
def test_accept_and_reject():
    assert policy.resource == "Guardrail"
    assert policy.type == "ToolCallCountGuardrail"
    assert policy.evaluate(
        GuardrailContext("tool.execute", metadata={"tool_call_count": 1})
    ).allowed
    assert not policy.evaluate(
        GuardrailContext("tool.execute", metadata={"tool_call_count": 2})
    ).allowed


@pytest.mark.unit
def test_unbound_operation():
    assert not policy.evaluate(GuardrailContext("unbound")).allowed
