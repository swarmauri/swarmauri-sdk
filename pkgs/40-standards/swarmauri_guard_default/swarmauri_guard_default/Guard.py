from typing import Literal

from pydantic import Field
from swarmauri_base.ComponentBase import ComponentBase
from swarmauri_base.guards import GuardBase
from swarmauri_standard.records.guardrails import GuardrailResult
from swarmauri_core.guardrails import IGuardrail, IGuardrailContext


@ComponentBase.register_type(GuardBase, "Guard")
class Guard(GuardBase):
    """Apply a fixed sequence of guardrails to every operation."""

    result_factory = GuardrailResult
    type: Literal["Guard"] = "Guard"

    guardrails: tuple[IGuardrail, ...] = Field(
        min_length=1, frozen=True, exclude=True
    )

    def policies_for(
        self, context: IGuardrailContext
    ) -> tuple[IGuardrail, ...]:
        """Use the same ordered checks on every call."""
        return self.guardrails
