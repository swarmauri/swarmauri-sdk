from typing import Literal

from pydantic import Field, StrictStr
from swarmauri_base.ComponentBase import ComponentBase
from swarmauri_base.guardrails import GuardrailBase
from swarmauri_core.guardrails import IGuardrailContext, IGuardrailResult
from swarmauri_standard.records.guardrails import GuardrailResult


@ComponentBase.register_type(GuardrailBase, "ToolDependencyGuardrail")
class ToolDependencyGuardrail(GuardrailBase):
    """Require successful prerequisite tools."""

    type: Literal["ToolDependencyGuardrail"] = "ToolDependencyGuardrail"

    requires: dict[str, frozenset[StrictStr]] = Field(min_length=1)

    def evaluate(self, context: IGuardrailContext) -> IGuardrailResult:
        history = context.metadata.get("completed_tools")
        name = context.metadata.get("tool_name")
        if (
            context.operation != "tool.execute"
            or not isinstance(name, str)
            or not name
            or not isinstance(history, (tuple, list))
            or not all(isinstance(item, str) for item in history)
        ):
            return GuardrailResult(False, "Missing tool history")
        if not self.requires.get(name, frozenset()).issubset(history):
            return GuardrailResult(False, "Tool order violation")
        return GuardrailResult(True)
