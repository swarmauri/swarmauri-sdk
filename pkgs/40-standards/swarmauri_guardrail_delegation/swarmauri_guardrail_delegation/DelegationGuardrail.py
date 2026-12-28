from typing import Literal

from pydantic import Field, StrictStr
from swarmauri_base.ComponentBase import ComponentBase
from swarmauri_base.guardrails import GuardrailBase
from swarmauri_core.guardrails import IGuardrailContext, IGuardrailResult
from swarmauri_standard.records.guardrails import GuardrailResult


@ComponentBase.register_type(GuardrailBase, "DelegationGuardrail")
class DelegationGuardrail(GuardrailBase):
    """Require an approved delegation target."""

    type: Literal["DelegationGuardrail"] = "DelegationGuardrail"

    allowed_delegates: frozenset[StrictStr] = Field(min_length=1, frozen=True)

    def evaluate(self, context: IGuardrailContext) -> IGuardrailResult:
        value = context.metadata.get("delegate")
        if (
            not isinstance(value, str)
            or not value.strip()
            or value not in self.allowed_delegates
        ):
            return GuardrailResult(False, "Unapproved delegate")
        return GuardrailResult(True)
