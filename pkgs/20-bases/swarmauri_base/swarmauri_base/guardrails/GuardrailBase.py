from typing import Literal

from pydantic import ConfigDict, Field
from swarmauri_core.guardrails import GuardrailContext, IGuardrail

from swarmauri_base.ComponentBase import ComponentBase, ResourceTypes


@ComponentBase.register_model()
class GuardrailBase(IGuardrail, ComponentBase):
    """Shared identity for guardrails with explicit policy configuration."""

    model_config = ConfigDict(extra="forbid")
    resource: Literal["Guardrail"] = Field(
        default=ResourceTypes.GUARDRAIL.value, frozen=True
    )
    type: Literal["GuardrailBase"] = "GuardrailBase"

    def claim(self, context: GuardrailContext) -> None:
        """Claim quota or raise GuardrailDenied."""
