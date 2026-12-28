from swarmauri_standard.records.guardrails import GuardrailContext
from swarmauri_guardrail_outputsize import OutputSizeGuardrail

policy = OutputSizeGuardrail(max_bytes=4)

context = GuardrailContext("predict", output="large")
assert not policy.evaluate(context).allowed
