from typing import Literal

from pydantic import ConfigDict, Field
from swarmauri_core.guardrails import (
    IGuardrail,
    IGuardrailContext,
    IGuardrailResult,
)

from swarmauri_base.ComponentBase import ComponentBase, ResourceTypes


@ComponentBase.register_model()
class GuardrailBase(IGuardrail, ComponentBase):
    """Shared identity for guardrails with explicit policy configuration."""

    model_config = ConfigDict(extra="forbid")
    resource: Literal["Guardrail"] = Field(
        default=ResourceTypes.GUARDRAIL.value, frozen=True
    )
    type: Literal["GuardrailBase"] = "GuardrailBase"

    def claim(self, context: IGuardrailContext) -> None:
        """Stateless policies do nothing.

        After admission, quota policies must reserve or raise GuardrailDenied.
        """
        return None

    def prepare(
        self, context: IGuardrailContext
    ) -> tuple[IGuardrailResult, tuple["GuardrailBase", ...]]:
        """Evaluate once and retain only claims selected by this decision."""
        result = self.evaluate(context)
        return result, (self,) if result.allowed else ()
