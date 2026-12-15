from swarmauri_core.guardrails import GuardrailContext
from swarmauri_guardrail_iteration import IterationGuardrail

policy = IterationGuardrail(max_iterations=2)
context = GuardrailContext("tool.execute", metadata={"iteration": 2})
assert policy.evaluate(context).allowed
