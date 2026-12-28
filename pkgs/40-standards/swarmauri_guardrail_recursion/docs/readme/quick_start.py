from swarmauri_standard.records.guardrails import GuardrailContext
from swarmauri_guardrail_recursion import RecursionGuardrail

policy = RecursionGuardrail(max_depth=2)

context = GuardrailContext("delegate", metadata={"recursion_depth": 2})
assert policy.evaluate(context).allowed
