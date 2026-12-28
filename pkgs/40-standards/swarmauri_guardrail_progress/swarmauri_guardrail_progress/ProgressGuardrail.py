from typing import Literal

from pydantic import Field
from swarmauri_base.ComponentBase import ComponentBase
from swarmauri_base.guardrails import GuardrailBase
from swarmauri_core.guardrails import IGuardrailContext, IGuardrailResult
from swarmauri_standard.records.guardrails import GuardrailResult


@ComponentBase.register_type(GuardrailBase, "ProgressGuardrail")
class ProgressGuardrail(GuardrailBase):
    """Limit consecutive steps without recorded progress."""

    type: Literal["ProgressGuardrail"] = "ProgressGuardrail"

    max_stalled_steps: int = Field(gt=0, strict=True)

    def evaluate(self, context: IGuardrailContext) -> IGuardrailResult:
        count = context.metadata.get("steps_without_progress")
        if type(count) is not int or not 0 <= count < self.max_stalled_steps:
            return GuardrailResult(False, "Missing progress or stalled run")
        return GuardrailResult(True)
