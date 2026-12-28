from swarmauri_core.guardrails import IGuardrail
from swarmauri_standard.records.guardrails import (
    AgentGuardrailContext,
    GuardrailResult,
)
from swarmauri_guard_agent import AgentGuard


class Check(IGuardrail):
    def evaluate(self, context):
        return GuardrailResult(context.operation == "agent.exec")


policy = AgentGuard(agent_ids=["assistant"], guardrails=[Check()])

context = AgentGuardrailContext("agent.exec", agent_id="other")
assert not policy.evaluate(context).allowed
