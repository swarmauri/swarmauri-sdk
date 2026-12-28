from swarmauri_standard.records.guardrails import GuardrailContext
from swarmauri_guardrail_schema import SchemaGuardrail

policy = SchemaGuardrail(json_schema={"type": "integer"})
context = GuardrailContext("tool.execute", input=3)
assert policy.evaluate(context).allowed
