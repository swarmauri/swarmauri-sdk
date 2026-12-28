from typing import Literal

from pydantic import Field
from swarmauri_base.ComponentBase import ComponentBase
from swarmauri_base.guards import GuardBase
from swarmauri_core.guardrails import GuardrailContext, IGuardrail


@ComponentBase.register_type(GuardBase, "Guard")
class Guard(GuardBase):
    """Apply a fixed sequence of guardrails to every operation."""

    type: Literal["Guard"] = "Guard"

    guardrails: tuple[IGuardrail, ...] = Field(
        min_length=1, frozen=True, exclude=True
    )

    def policies_for(
        self, context: GuardrailContext
    ) -> tuple[IGuardrail, ...]:
        """Use the same ordered checks on every call."""
        return self.guardrails
