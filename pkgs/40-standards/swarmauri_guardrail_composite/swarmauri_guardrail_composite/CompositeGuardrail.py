from typing import Literal

from pydantic import Field, SerializeAsAny, field_validator
from swarmauri_base.ComponentBase import ComponentBase
from swarmauri_base.guardrails import GuardrailBase
from swarmauri_core.guardrails import (
    GuardrailContext,
    GuardrailResult,
    IGuardrail,
)


@ComponentBase.register_type(GuardrailBase, "CompositeGuardrail")
class CompositeGuardrail(GuardrailBase):
    """Require unanimous approval from an ordered set of policies."""

    type: Literal["CompositeGuardrail"] = "CompositeGuardrail"
    guardrails: tuple[SerializeAsAny[IGuardrail], ...] = Field(
        min_length=1, frozen=True
    )

    @field_validator("guardrails", mode="before")
    @classmethod
    def _restore_children(cls, values):
        """Restore only guardrail types registered by imported packages."""
        if not isinstance(values, (list, tuple)):
            raise ValueError("Expected an ordered sequence of guardrails")
        children = []
        for value in values:
            if isinstance(value, dict):
                kind = value.get("type")
                registry = ComponentBase._registry["GuardrailBase"]["subtypes"]
                if not isinstance(kind, str) or kind not in registry:
                    raise ValueError("Unknown guardrail type")
                value = registry[kind].model_validate(value)
            children.append(value)
        return children

    def evaluate(self, context: GuardrailContext) -> GuardrailResult:
        """Return the first denial, identifying the child that reported it."""
        for index, child in enumerate(self.guardrails):
            result = child.evaluate(context)
            if not result.allowed:
                return GuardrailResult(
                    False,
                    result.reason,
                    {
                        "index": index,
                        "guardrail": type(child).__name__,
                        "details": result.metadata,
                    },
                )
        return GuardrailResult(True)

    def claim(self, context: GuardrailContext) -> None:
        """Claim quotas in order after all children have approved."""
        for child in self.guardrails:
            if isinstance(child, GuardrailBase):
                child.claim(context)
