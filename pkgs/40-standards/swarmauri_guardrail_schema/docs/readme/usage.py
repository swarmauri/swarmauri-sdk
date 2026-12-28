from swarmauri_standard.records.guardrails import GuardrailContext
from swarmauri_guardrail_schema import SchemaGuardrail

policy = SchemaGuardrail(json_schema={"type": "integer"})
context = GuardrailContext("tool.execute", input="three")
assert not policy.evaluate(context).allowed
