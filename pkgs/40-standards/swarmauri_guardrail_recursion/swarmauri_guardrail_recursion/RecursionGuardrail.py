from typing import Literal

from pydantic import Field
from swarmauri_base.ComponentBase import ComponentBase
from swarmauri_base.guardrails import GuardrailBase
from swarmauri_core.guardrails import IGuardrailContext, IGuardrailResult
from swarmauri_standard.records.guardrails import GuardrailResult


@ComponentBase.register_type(GuardrailBase, "RecursionGuardrail")
class RecursionGuardrail(GuardrailBase):
    """Reject calls above a configured nesting depth."""

    type: Literal["RecursionGuardrail"] = "RecursionGuardrail"

    max_depth: int = Field(ge=0, strict=True)

    def evaluate(self, context: IGuardrailContext) -> IGuardrailResult:
        depth = context.metadata.get("recursion_depth")
        if type(depth) is not int or not 0 <= depth <= self.max_depth:
            return GuardrailResult(
                False, "Invalid or excessive recursion depth"
            )
        return GuardrailResult(True)
