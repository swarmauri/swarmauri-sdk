from collections.abc import Callable
from typing import Literal

from pydantic import Field
from swarmauri_base.ComponentBase import ComponentBase
from swarmauri_base.guardrails import GuardrailBase
from swarmauri_core.guardrails import IGuardrailContext, IGuardrailResult
from swarmauri_standard.records.guardrails import GuardrailResult


@ComponentBase.register_type(GuardrailBase, "SemanticContentGuardrail")
class SemanticContentGuardrail(GuardrailBase):
    """Reject content above a semantic risk threshold."""

    type: Literal["SemanticContentGuardrail"] = "SemanticContentGuardrail"

    scorer: Callable[[IGuardrailContext], float] = Field(
        exclude=True, frozen=True
    )
    threshold: float = Field(ge=0, le=1, strict=True)

    def evaluate(self, context: IGuardrailContext) -> IGuardrailResult:
        if context.input is None and context.output is None:
            return GuardrailResult(False, "Missing content")
        score = self.scorer(context)
        if type(score) not in (float, int) or not 0 <= score <= 1:
            return GuardrailResult(False, "Invalid score")
        allowed = score <= self.threshold
        return GuardrailResult(
            allowed,
            None if allowed else "Score outside threshold",
            {"score": score},
        )
