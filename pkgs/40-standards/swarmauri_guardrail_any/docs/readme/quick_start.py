from swarmauri_core.guardrails import IGuardrail
from swarmauri_standard.records.guardrails import (
    GuardrailContext,
    GuardrailResult,
)
from swarmauri_guardrail_any import AnyGuardrail


class Matches(IGuardrail):
    def __init__(self, name):
        self.name = name

    def evaluate(self, context):
        return GuardrailResult(context.operation == self.name)


policy = AnyGuardrail(guardrails=[Matches("read"), Matches("list")])

context = GuardrailContext("list")
assert policy.evaluate(context).allowed
