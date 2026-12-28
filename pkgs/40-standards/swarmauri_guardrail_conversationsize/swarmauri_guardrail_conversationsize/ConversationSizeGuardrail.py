from collections.abc import Sequence
from typing import Literal

from pydantic import Field
from swarmauri_base.ComponentBase import ComponentBase
from swarmauri_base.guardrails import GuardrailBase
from swarmauri_core.guardrails import IGuardrailContext, IGuardrailResult
from swarmauri_standard.records.guardrails import GuardrailResult


@ComponentBase.register_type(GuardrailBase, "ConversationSizeGuardrail")
class ConversationSizeGuardrail(GuardrailBase):
    """Limit the number of messages in a transcript."""

    type: Literal["ConversationSizeGuardrail"] = "ConversationSizeGuardrail"

    max_messages: int = Field(ge=0, strict=True)

    def evaluate(self, context: IGuardrailContext) -> IGuardrailResult:
        history = getattr(context.input, "messages", context.input)
        if isinstance(history, (str, bytes)) or not isinstance(
            history, Sequence
        ):
            return GuardrailResult(False, "Missing message sequence")
        if len(history) > self.max_messages:
            return GuardrailResult(False, "Conversation too large")
        return GuardrailResult(True)
