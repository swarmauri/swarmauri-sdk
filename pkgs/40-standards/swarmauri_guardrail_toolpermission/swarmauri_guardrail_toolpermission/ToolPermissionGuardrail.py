from typing import Literal

from pydantic import Field, StrictStr
from swarmauri_base.ComponentBase import ComponentBase
from swarmauri_base.guardrails import GuardrailBase
from swarmauri_core.guardrails import IGuardrailContext, IGuardrailResult
from swarmauri_standard.records.guardrails import GuardrailResult


@ComponentBase.register_type(GuardrailBase, "ToolPermissionGuardrail")
class ToolPermissionGuardrail(GuardrailBase):
    """Allow exact tool names with explicit denials taking precedence."""

    type: Literal["ToolPermissionGuardrail"] = "ToolPermissionGuardrail"

    allowed_tools: frozenset[StrictStr] = Field(
        default_factory=frozenset, frozen=True
    )
    denied_tools: frozenset[StrictStr] = Field(
        default_factory=frozenset, frozen=True
    )

    def evaluate(self, context: IGuardrailContext) -> IGuardrailResult:
        name = context.metadata.get("tool_name")
        if (
            context.operation != "tool.execute"
            or not isinstance(name, str)
            or not name.strip()
            or name in self.denied_tools
            or name not in self.allowed_tools
        ):
            return GuardrailResult(False, "Tool not permitted")
        return GuardrailResult(True)
