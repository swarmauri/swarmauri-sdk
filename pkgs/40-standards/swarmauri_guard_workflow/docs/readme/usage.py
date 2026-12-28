from swarmauri_core.guardrails import IGuardrail
from swarmauri_standard.records.guardrails import (
    GuardrailResult,
    WorkflowGuardrailContext,
)
from swarmauri_guard_workflow import WorkflowGuard


class Check(IGuardrail):
    def evaluate(self, context):
        return GuardrailResult(context.operation == "workflow.step")


policy = WorkflowGuard(drivers=["local"], guardrails=[Check()])

context = WorkflowGuardrailContext(
    "workflow.step", execution_id="run1", driver="other", revision=0
)
assert not policy.evaluate(context).allowed
