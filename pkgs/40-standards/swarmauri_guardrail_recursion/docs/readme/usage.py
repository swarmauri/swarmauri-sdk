from swarmauri_guardrailrecords_default import GuardrailContext
from swarmauri_guardrail_recursion import RecursionGuardrail

policy = RecursionGuardrail(max_depth=2)

context = GuardrailContext("delegate", metadata={"recursion_depth": 3})
assert not policy.evaluate(context).allowed
