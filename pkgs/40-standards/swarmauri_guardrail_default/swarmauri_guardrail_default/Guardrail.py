from typing import Literal

from pydantic import Field, StrictStr
from swarmauri_base.ComponentBase import ComponentBase
from swarmauri_base.guardrails import GuardrailBase
from swarmauri_core.guardrails import IGuardrailContext, IGuardrailResult
from swarmauri_standard.records.guardrails import GuardrailResult


@ComponentBase.register_type(GuardrailBase, "Guardrail")
class Guardrail(GuardrailBase):
    """Allow only exact operation names in the configured set."""

    type: Literal["Guardrail"] = "Guardrail"
    allowed_operations: frozenset[StrictStr] = Field(
        default_factory=frozenset, frozen=True
    )

    def evaluate(self, context: IGuardrailContext) -> IGuardrailResult:
        """Deny unlisted operations, including when no rules are configured."""
        if context.operation in self.allowed_operations:
            return GuardrailResult(True)
        return GuardrailResult(False, "Operation not allowed")
