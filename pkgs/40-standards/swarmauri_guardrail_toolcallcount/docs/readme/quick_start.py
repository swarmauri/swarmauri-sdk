from swarmauri_standard.records.guardrails import GuardrailContext
from swarmauri_guardrail_toolcallcount import ToolCallCountGuardrail

policy = ToolCallCountGuardrail(max_calls=2)

context = GuardrailContext("tool.execute", metadata={"tool_call_count": 1})
assert policy.evaluate(context).allowed
