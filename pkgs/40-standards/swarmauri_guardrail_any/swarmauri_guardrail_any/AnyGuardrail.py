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


@ComponentBase.register_type(GuardrailBase, "AnyGuardrail")
class AnyGuardrail(GuardrailBase):
    """Allow the first approving alternative."""

    type: Literal["AnyGuardrail"] = "AnyGuardrail"

    guardrails: tuple[IGuardrail, ...] = Field(
        min_length=1, frozen=True, exclude=True
    )

    def evaluate(self, context: IGuardrailContext) -> IGuardrailResult:
        return self.prepare(context)[0]

    def prepare(self, context: IGuardrailContext):
        for policy in self.guardrails:
            result, claims = prepare_policy(policy, context)
            if result.allowed:
                return result, claims
        return GuardrailResult(
            False, "No alternative allowed the operation"
        ), ()
