from swarmauri_standard.records.guardrails import (
    GuardrailContext,
    GuardrailResult,
)

context = GuardrailContext("document.read")
decision = GuardrailResult(context.operation == "document.read")
assert decision
