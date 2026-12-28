from swarmauri_guardrailrecords_default import GuardrailContext
from swarmauri_guardrail_default import Guardrail

policy = Guardrail(allowed_operations=["read"])
assert policy.evaluate(GuardrailContext("read")).allowed
