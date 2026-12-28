from typing import Literal

from pydantic import Field
from swarmauri_base.ComponentBase import ComponentBase
from swarmauri_base.guardrails import GuardrailBase
from swarmauri_core.guardrails import IGuardrailContext, IGuardrailResult
from swarmauri_standard.records.guardrails import GuardrailResult


@ComponentBase.register_type(GuardrailBase, "ToolCallCountGuardrail")
class ToolCallCountGuardrail(GuardrailBase):
    """Limit the number of attempted tool calls per run."""

    type: Literal["ToolCallCountGuardrail"] = "ToolCallCountGuardrail"

    max_calls: int = Field(ge=0, strict=True)

    def evaluate(self, context: IGuardrailContext) -> IGuardrailResult:
        count = context.metadata.get("tool_call_count")
        if (
            context.operation != "tool.execute"
            or type(count) is not int
            or not 0 <= count < self.max_calls
        ):
            return GuardrailResult(
                False, "Missing count or call limit reached"
            )
        return GuardrailResult(True)
