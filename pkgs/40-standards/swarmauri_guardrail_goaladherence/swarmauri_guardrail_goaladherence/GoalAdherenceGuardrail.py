from collections.abc import Callable
from typing import Literal

from pydantic import Field
from swarmauri_base.ComponentBase import ComponentBase
from swarmauri_base.guardrails import GuardrailBase
from swarmauri_core.guardrails import IGuardrailContext, IGuardrailResult
from swarmauri_standard.records.guardrails import GuardrailResult


@ComponentBase.register_type(GuardrailBase, "GoalAdherenceGuardrail")
class GoalAdherenceGuardrail(GuardrailBase):
    """Require a minimum goal alignment score."""

    type: Literal["GoalAdherenceGuardrail"] = "GoalAdherenceGuardrail"

    scorer: Callable[[IGuardrailContext], float] = Field(
        exclude=True, frozen=True
    )
    threshold: float = Field(ge=0, le=1, strict=True)

    def evaluate(self, context: IGuardrailContext) -> IGuardrailResult:
        goal = context.metadata.get("goal")
        if not isinstance(goal, str) or not goal.strip():
            return GuardrailResult(False, "Missing goal")
        score = self.scorer(context)
        if type(score) not in (float, int) or not 0 <= score <= 1:
            return GuardrailResult(False, "Invalid score")
        allowed = score >= self.threshold
        return GuardrailResult(
            allowed,
            None if allowed else "Score outside threshold",
            {"score": score},
        )
