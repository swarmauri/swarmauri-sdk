from swarmauri_core.guardrails.IGuardrailContext import IGuardrailContext
from swarmauri_core.guardrails.IGuardrailResult import IGuardrailResult
from typing import Literal
from swarmauri_base.ComponentBase import ComponentBase
from swarmauri_base.guardrails.GuardrailBase import GuardrailBase
from swarmauri_standard.records.guardrails import (
    GuardrailResult,
)
from pydantic import Field, model_validator


@ComponentBase.register_type(GuardrailBase, "NegativeKnowledgePolicy")
class NegativeKnowledgePolicy(GuardrailBase):
    """Exclude rejected candidate identities only within their
    matching evidence scope."""

    type: Literal["NegativeKnowledgePolicy"] = "NegativeKnowledgePolicy"
    scope: str = Field(frozen=True, min_length=1)
    rejected: frozenset[str] = Field(frozen=True)

    @model_validator(mode="after")
    def validate_keys(self):
        if not self.scope.strip() or any(
            not key.strip() for key in self.rejected
        ):
            raise ValueError("Empty identity or scope")
        return self

    def evaluate(self, context: IGuardrailContext) -> IGuardrailResult:
        key = context.input
        scope = context.metadata.get("scope")
        if context.operation != "propose" or not all(
            isinstance(v, str) and v.strip() for v in (key, scope)
        ):
            return GuardrailResult(False, "Missing proposal identity or scope")
        if scope == self.scope and key in self.rejected:
            return GuardrailResult(False, "Previously rejected in this scope")
        return GuardrailResult(True)
