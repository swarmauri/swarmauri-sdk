from swarmauri_core.guardrails import (
    GuardrailContext,
    GuardrailResult,
    IGuardrail,
)
from swarmauri_guard_default import Guard


class ReadOnly(IGuardrail):
    def evaluate(self, context):
        return GuardrailResult(context.operation == "read")


guard = Guard(guardrails=[ReadOnly()])
guard.enforce(GuardrailContext("read"))
