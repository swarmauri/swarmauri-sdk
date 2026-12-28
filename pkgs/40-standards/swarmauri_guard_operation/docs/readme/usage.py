from swarmauri_core.guardrails import IGuardrail
from swarmauri_standard.records.guardrails import (
    GuardrailContext,
    GuardrailResult,
)
from swarmauri_guard_operation import OperationGuard


class ReadOnly(IGuardrail):
    def evaluate(self, context):
        return GuardrailResult(context.operation == "read")


guard = OperationGuard(bindings={"read": [ReadOnly()]})
assert not guard.evaluate(GuardrailContext("write")).allowed
