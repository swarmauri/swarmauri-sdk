from typing import Literal

from pydantic import Field
from swarmauri_base.ComponentBase import ComponentBase
from swarmauri_base.guardrails import GuardrailBase
from swarmauri_core.guardrails import IGuardrailContext, IGuardrailResult
from swarmauri_standard.records.guardrails import GuardrailResult


@ComponentBase.register_type(GuardrailBase, "IterationGuardrail")
class IterationGuardrail(GuardrailBase):
    """Limit one-based model iterations across a checkpointed run."""

    type: Literal["IterationGuardrail"] = "IterationGuardrail"

    max_iterations: int = Field(gt=0, strict=True, frozen=True)

    def evaluate(self, context: IGuardrailContext) -> IGuardrailResult:
        step = context.metadata.get("iteration")
        if type(step) is not int or step < 1:
            return GuardrailResult(False, "Invalid iteration")
        if step > self.max_iterations:
            return GuardrailResult(False, "Iteration limit exceeded")
        return GuardrailResult(True)
