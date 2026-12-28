from swarmauri_guardrailrecords_default import GuardrailContext
from swarmauri_guardrail_outputsize import OutputSizeGuardrail

policy = OutputSizeGuardrail(max_bytes=4)

context = GuardrailContext("predict", output="data")
assert policy.evaluate(context).allowed
