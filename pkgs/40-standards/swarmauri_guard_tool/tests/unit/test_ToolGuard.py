import pytest
from swarmauri_core.guardrails import IGuardrail
from swarmauri_standard.records.guardrails import (
    GuardrailContext,
    GuardrailResult,
    ToolGuardrailContext,
)
from swarmauri_guard_tool import ToolGuard


class Check(IGuardrail):
    def evaluate(self, context):
        return GuardrailResult(context.operation == "tool.execute")


policy = ToolGuard(tool_names=["lookup"], guardrails=[Check()])


@pytest.mark.unit
def test_accept_and_reject():
    assert policy.resource == "Guard"
    assert policy.type == "ToolGuard"
    assert policy.evaluate(
        ToolGuardrailContext("tool.execute", tool_name="lookup")
    ).allowed
    assert not policy.evaluate(
        ToolGuardrailContext("tool.execute", tool_name="write")
    ).allowed


@pytest.mark.unit
def test_missing_context_is_denied():
    assert not policy.evaluate(GuardrailContext("unbound")).allowed


@pytest.mark.unit
def test_child_denial():
    from swarmauri_base.guardrails import GuardrailDenied

    with pytest.raises(GuardrailDenied):
        policy.enforce(ToolGuardrailContext("unexpected", tool_name="lookup"))
