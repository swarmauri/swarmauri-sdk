from swarmauri_standard.records.guardrails import GuardrailContext
from swarmauri_guardrail_toolpermission import ToolPermissionGuardrail

policy = ToolPermissionGuardrail(allowed_tools=["search"])
context = GuardrailContext("tool.execute", metadata={"tool_name": "delete"})
assert not policy.evaluate(context).allowed
