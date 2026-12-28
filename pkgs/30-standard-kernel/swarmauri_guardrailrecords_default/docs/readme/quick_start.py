from swarmauri_guardrailrecords_default import (
    GuardrailContext,
    GuardrailResult,
)

context = GuardrailContext("document.read")
decision = GuardrailResult(context.operation == "document.read")
assert decision
