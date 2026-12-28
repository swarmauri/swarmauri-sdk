import pytest
from swarmauri_core.guardrails import IGuardrail
from swarmauri_standard.records.guardrails import (
    AgentGuardrailContext,
    GuardrailContext,
    GuardrailResult,
)
from swarmauri_guard_agent import AgentGuard


class Check(IGuardrail):
    def evaluate(self, context):
        return GuardrailResult(context.operation == "agent.exec")


policy = AgentGuard(agent_ids=["assistant"], guardrails=[Check()])


@pytest.mark.unit
def test_accept_and_reject():
    assert policy.resource == "Guard"
    assert policy.type == "AgentGuard"
    assert policy.evaluate(
        AgentGuardrailContext(
            "agent.exec", agent_id="assistant", run_id="run1", iteration=1
        )
    ).allowed
    assert not policy.evaluate(
        AgentGuardrailContext("agent.exec", agent_id="other")
    ).allowed


@pytest.mark.unit
def test_missing_context_is_denied():
    assert not policy.evaluate(GuardrailContext("unbound")).allowed


@pytest.mark.unit
def test_child_denial():
    from swarmauri_base.guardrails import GuardrailDenied

    with pytest.raises(GuardrailDenied):
        policy.enforce(
            AgentGuardrailContext(
                "unexpected", agent_id="assistant", run_id="run1", iteration=1
            )
        )
