from typing import Literal

from pydantic import Field
from swarmauri_base.ComponentBase import ComponentBase
from swarmauri_base.guardrails import GuardrailBase
from swarmauri_core.guardrails import (
    GuardrailContext,
    GuardrailResult,
    IGuardrail,
)


@ComponentBase.register_type(GuardrailBase, "NotGuardrail")
class NotGuardrail(GuardrailBase):
    """Invert a guardrail decision without claiming its quota."""

    type: Literal["NotGuardrail"] = "NotGuardrail"

    guardrail: IGuardrail = Field(frozen=True, exclude=True)

    def evaluate(self, context: GuardrailContext) -> GuardrailResult:
        if self.guardrail.evaluate(context).allowed:
            return GuardrailResult(False, "Negated predicate matched")
        return GuardrailResult(True)
