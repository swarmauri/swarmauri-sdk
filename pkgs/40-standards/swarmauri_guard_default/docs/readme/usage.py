from swarmauri_core.guardrails import IGuardrail
from swarmauri_standard.records.guardrails import (
    GuardrailContext,
    GuardrailResult,
)
from swarmauri_guard_default import Guard


class ReadOnly(IGuardrail):
    def evaluate(self, context):
        return GuardrailResult(context.operation == "read")


guard = Guard(guardrails=[ReadOnly()])
assert not guard.evaluate(GuardrailContext("write")).allowed
