from typing import Literal

from pydantic import Field
from swarmauri_base.ComponentBase import ComponentBase
from swarmauri_base.guardrails import GuardrailBase
from swarmauri_core.guardrails import IGuardrailContext, IGuardrailResult
from swarmauri_standard.records.guardrails import GuardrailResult


@ComponentBase.register_type(GuardrailBase, "LoopDetectionGuardrail")
class LoopDetectionGuardrail(GuardrailBase):
    """Detect repeated trailing cycles in execution history."""

    type: Literal["LoopDetectionGuardrail"] = "LoopDetectionGuardrail"

    max_repetitions: int = Field(default=3, ge=2, strict=True)
    max_period: int = Field(default=4, gt=0, strict=True)

    def evaluate(self, context: IGuardrailContext) -> IGuardrailResult:
        history = context.metadata.get("history", context.input)
        if not isinstance(history, (list, tuple)):
            return GuardrailResult(False, "Missing execution history")
        for width in range(
            1, min(self.max_period, len(history) // self.max_repetitions) + 1
        ):
            if (
                history[-width * self.max_repetitions :]
                == history[-width:] * self.max_repetitions
            ):
                return GuardrailResult(False, "Repeated execution cycle")
        return GuardrailResult(True)
