from typing import Literal

from pydantic import Field, StrictStr
from swarmauri_base.ComponentBase import ComponentBase
from swarmauri_base.guardrails import GuardrailBase
from swarmauri_core.guardrails import IGuardrailContext, IGuardrailResult
from swarmauri_standard.records.guardrails import GuardrailResult


@ComponentBase.register_type(GuardrailBase, "SideEffectGuardrail")
class SideEffectGuardrail(GuardrailBase):
    """Restrict declared operation side effects."""

    type: Literal["SideEffectGuardrail"] = "SideEffectGuardrail"

    allowed_effects: frozenset[StrictStr] = Field(min_length=1, frozen=True)

    def evaluate(self, context: IGuardrailContext) -> IGuardrailResult:
        value = context.metadata.get("side_effect")
        if (
            not isinstance(value, str)
            or not value.strip()
            or value not in self.allowed_effects
        ):
            return GuardrailResult(False, "Unapproved side_effect")
        return GuardrailResult(True)
