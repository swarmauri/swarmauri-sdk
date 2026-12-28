from typing import Literal

from pydantic import Field
from swarmauri_base.ComponentBase import ComponentBase
from swarmauri_base.guardrails import GuardrailBase
from swarmauri_base.guardrails.enforcement import prepare_policy
from swarmauri_core.guardrails import (
    IGuardrail,
    IGuardrailContext,
    IGuardrailResult,
)
from swarmauri_standard.records.guardrails import GuardrailResult


@ComponentBase.register_type(GuardrailBase, "ConditionalGuardrail")
class ConditionalGuardrail(GuardrailBase):
    """Select one policy according to a predicate."""

    type: Literal["ConditionalGuardrail"] = "ConditionalGuardrail"

    condition: IGuardrail = Field(frozen=True, exclude=True)
    then: IGuardrail = Field(frozen=True, exclude=True)
    otherwise: IGuardrail | None = Field(
        default=None, frozen=True, exclude=True
    )

    def evaluate(self, context: IGuardrailContext) -> IGuardrailResult:
        return self.prepare(context)[0]

    def prepare(self, context: IGuardrailContext):
        branch = (
            self.then
            if self.condition.evaluate(context).allowed
            else self.otherwise
        )
        if branch is None:
            return GuardrailResult(False, "No matching branch"), ()
        return prepare_policy(branch, context)
