from math import isfinite
from typing import Literal

from pydantic import Field
from swarmauri_base.ComponentBase import ComponentBase
from swarmauri_base.guardrails import GuardrailBase
from swarmauri_core.guardrails import IGuardrailContext, IGuardrailResult
from swarmauri_standard.records.guardrails import GuardrailResult


@ComponentBase.register_type(GuardrailBase, "TimeGuardrail")
class TimeGuardrail(GuardrailBase):
    """Deny work at or beyond the configured elapsed time limit."""

    type: Literal["TimeGuardrail"] = "TimeGuardrail"

    max_seconds: float = Field(
        gt=0, strict=True, allow_inf_nan=False, frozen=True
    )

    def evaluate(self, context: IGuardrailContext) -> IGuardrailResult:
        elapsed = context.metadata.get("elapsed_seconds")
        if (
            type(elapsed) not in (int, float)
            or elapsed < 0
            or (isinstance(elapsed, float) and not isfinite(elapsed))
        ):
            return GuardrailResult(False, "Invalid elapsed time")
        if elapsed >= self.max_seconds:
            return GuardrailResult(False, "Time limit reached")
        return GuardrailResult(True)
