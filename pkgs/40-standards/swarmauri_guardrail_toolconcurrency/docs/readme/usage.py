from swarmauri_standard.records.guardrails import GuardrailContext
from swarmauri_guardrail_toolconcurrency import ToolConcurrencyGuardrail

policy = ToolConcurrencyGuardrail(max_concurrent=1)

context = GuardrailContext("predict")
assert not policy.evaluate(context).allowed
