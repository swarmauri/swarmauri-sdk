from swarmauri_core.guardrails import IGuardrail
from swarmauri_standard.records.guardrails import (
    GuardrailContext,
    GuardrailResult,
)
from swarmauri_guardrail_conditional import ConditionalGuardrail


class Matches(IGuardrail):
    def __init__(self, name):
        self.name = name

    def evaluate(self, context):
        return GuardrailResult(context.operation == self.name)


policy = ConditionalGuardrail(condition=Matches("read"), then=Matches("read"))

context = GuardrailContext("write")
assert not policy.evaluate(context).allowed
