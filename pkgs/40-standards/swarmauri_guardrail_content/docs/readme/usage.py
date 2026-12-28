from swarmauri_guardrailrecords_default import GuardrailContext
from swarmauri_guardrail_content import ContentGuardrail

policy = ContentGuardrail(blocked_terms=["private"])
context = GuardrailContext("tool.execute", input=["PRIVATE"])
assert not policy.evaluate(context).allowed
