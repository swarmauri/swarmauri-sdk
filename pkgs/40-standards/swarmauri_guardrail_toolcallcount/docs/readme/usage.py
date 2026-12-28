from swarmauri_standard.records.guardrails import GuardrailContext
from swarmauri_guardrail_toolcallcount import ToolCallCountGuardrail

policy = ToolCallCountGuardrail(max_calls=2)

context = GuardrailContext("tool.execute", metadata={"tool_call_count": 2})
assert not policy.evaluate(context).allowed
