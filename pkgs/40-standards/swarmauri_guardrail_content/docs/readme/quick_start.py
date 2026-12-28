from swarmauri_standard.records.guardrails import GuardrailContext
from swarmauri_guardrail_content import ContentGuardrail

policy = ContentGuardrail(blocked_terms=["private"])
context = GuardrailContext("tool.execute", input={"text": "public"})
assert policy.evaluate(context).allowed
