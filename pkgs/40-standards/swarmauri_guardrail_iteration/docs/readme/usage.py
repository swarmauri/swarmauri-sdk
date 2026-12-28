from swarmauri_standard.records.guardrails import GuardrailContext
from swarmauri_guardrail_iteration import IterationGuardrail

policy = IterationGuardrail(max_iterations=2)
context = GuardrailContext("tool.execute", metadata={"iteration": 3})
assert not policy.evaluate(context).allowed
