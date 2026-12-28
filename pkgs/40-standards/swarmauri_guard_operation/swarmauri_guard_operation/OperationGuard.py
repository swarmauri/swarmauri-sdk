from typing import Literal

from pydantic import Field
from swarmauri_base.ComponentBase import ComponentBase
from swarmauri_base.guards import GuardBase
from swarmauri_core.guardrails import GuardrailContext, IGuardrail


@ComponentBase.register_type(GuardBase, "OperationGuard")
class OperationGuard(GuardBase):
    """Select guardrails by exact operation name."""

    type: Literal["OperationGuard"] = "OperationGuard"

    bindings: dict[str, tuple[IGuardrail, ...]] = Field(
        min_length=1, frozen=True, exclude=True
    )

    def policies_for(
        self, context: GuardrailContext
    ) -> tuple[IGuardrail, ...]:
        """An unbound name or empty policy set denies admission."""
        return self.bindings.get(context.operation, ())
