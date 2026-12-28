from swarmauri_standard.records.guardrails import GuardrailContext
from swarmauri_guardrail_pii import PIIGuardrail

policy = PIIGuardrail()

context = GuardrailContext("predict", input="Hello")
assert policy.evaluate(context).allowed
