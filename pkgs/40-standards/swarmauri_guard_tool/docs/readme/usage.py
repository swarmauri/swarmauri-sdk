from swarmauri_core.guardrails import IGuardrail
from swarmauri_standard.records.guardrails import (
    GuardrailResult,
    ToolGuardrailContext,
)
from swarmauri_guard_tool import ToolGuard


class Check(IGuardrail):
    def evaluate(self, context):
        return GuardrailResult(context.operation == "tool.execute")


policy = ToolGuard(tool_names=["lookup"], guardrails=[Check()])

context = ToolGuardrailContext("tool.execute", tool_name="write")
assert not policy.evaluate(context).allowed
