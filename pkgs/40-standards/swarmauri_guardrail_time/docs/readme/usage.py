from swarmauri_standard.records.guardrails import GuardrailContext
from swarmauri_guardrail_time import TimeGuardrail

policy = TimeGuardrail(max_seconds=5)
context = GuardrailContext("tool.execute", metadata={"elapsed_seconds": 5})
assert not policy.evaluate(context).allowed
