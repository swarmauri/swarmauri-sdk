from typing import Literal

from pydantic import Field
from swarmauri_base.ComponentBase import ComponentBase
from swarmauri_base.guardrails import GuardrailBase
from swarmauri_core.guardrails import IGuardrailContext, IGuardrailResult
from swarmauri_standard.records.guardrails import GuardrailResult


@ComponentBase.register_type(GuardrailBase, "TokenGuardrail")
class TokenGuardrail(GuardrailBase):
    """Limit input, planned output and cumulative token usage."""

    type: Literal["TokenGuardrail"] = "TokenGuardrail"

    max_tokens: int = Field(ge=0, strict=True, frozen=True)
    max_input_tokens: int | None = Field(
        default=None, ge=0, strict=True, frozen=True
    )
    max_output_tokens: int | None = Field(
        default=None, ge=0, strict=True, frozen=True
    )

    def evaluate(self, context: IGuardrailContext) -> IGuardrailResult:
        data = context.metadata
        incoming = data.get("input_tokens")
        outgoing = data.get("output_tokens")
        prior = data.get("previous_tokens", 0)
        if any(
            type(n) is not int or n < 0 for n in (incoming, outgoing, prior)
        ):
            return GuardrailResult(False, "Invalid token counts")
        if (
            self.max_input_tokens is not None
            and incoming > self.max_input_tokens
        ):
            return GuardrailResult(False, "Input token limit exceeded")
        if (
            self.max_output_tokens is not None
            and outgoing > self.max_output_tokens
        ):
            return GuardrailResult(False, "Output token limit exceeded")
        if prior + incoming + outgoing > self.max_tokens:
            return GuardrailResult(False, "Total token limit exceeded")
        return GuardrailResult(True)
