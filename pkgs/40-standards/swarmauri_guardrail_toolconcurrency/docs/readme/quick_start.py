from swarmauri_standard.records.guardrails import GuardrailContext
from swarmauri_guardrail_toolconcurrency import ToolConcurrencyGuardrail

policy = ToolConcurrencyGuardrail(max_concurrent=1)

context = GuardrailContext("tool.execute")
assert policy.evaluate(context).allowed
