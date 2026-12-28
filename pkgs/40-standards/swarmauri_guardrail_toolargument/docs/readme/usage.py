from swarmauri_standard.records.guardrails import GuardrailContext
from swarmauri_guardrail_toolargument import ToolArgumentGuardrail

policy = ToolArgumentGuardrail(allowed_values={"limit": [1, 2]})

context = GuardrailContext("tool.execute", input={"limit": True})
assert not policy.evaluate(context).allowed
