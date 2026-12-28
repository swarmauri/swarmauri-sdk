from swarmauri_guardrailrecords_default import GuardrailContext
from swarmauri_guardrail_pii import PIIGuardrail

policy = PIIGuardrail()

context = GuardrailContext("predict", output={"text": "user@example.org"})
assert not policy.evaluate(context).allowed
