from collections.abc import Mapping
from typing import Literal

from pydantic import BaseModel, Field, StrictStr, field_validator
from swarmauri_base.ComponentBase import ComponentBase
from swarmauri_base.guardrails import GuardrailBase
from swarmauri_core.guardrails import IGuardrailContext, IGuardrailResult
from swarmauri_standard.records.guardrails import GuardrailResult


@ComponentBase.register_type(GuardrailBase, "ContentGuardrail")
class ContentGuardrail(GuardrailBase):
    """Reject case-insensitive literal substrings in nested text values."""

    type: Literal["ContentGuardrail"] = "ContentGuardrail"

    blocked_terms: tuple[StrictStr, ...] = Field(min_length=1, frozen=True)

    @field_validator("blocked_terms")
    @classmethod
    def normalize(cls, terms):
        if any(not term.strip() for term in terms):
            raise ValueError("Empty blocked term")
        return tuple(term.casefold() for term in terms)

    def _blocked(self, value: object) -> bool:
        if isinstance(value, BaseModel):
            value = value.model_dump()
        if isinstance(value, Mapping):
            return any(self._blocked(item) for item in value.values())
        if isinstance(value, (list, tuple)):
            return any(self._blocked(item) for item in value)
        if isinstance(value, str):
            folded = value.casefold()
            return any(term in folded for term in self.blocked_terms)
        return value is not None and not isinstance(value, (bool, int, float))

    def evaluate(self, context: IGuardrailContext) -> IGuardrailResult:
        if self._blocked(context.input) or self._blocked(context.output):
            return GuardrailResult(False, "Blocked or unsupported content")
        return GuardrailResult(True)
