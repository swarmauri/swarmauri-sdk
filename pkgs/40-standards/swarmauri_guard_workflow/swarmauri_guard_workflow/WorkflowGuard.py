from typing import Literal

from pydantic import Field, StrictStr
from swarmauri_base.ComponentBase import ComponentBase
from swarmauri_base.guards import GuardBase
from swarmauri_standard.records.guardrails import GuardrailResult
from swarmauri_core.guardrails import (
    IGuardrail,
    IGuardrailContext,
    IWorkflowGuardrailContext,
)


@ComponentBase.register_type(GuardBase, "WorkflowGuard")
class WorkflowGuard(GuardBase):
    """Apply workflow policies to matching contexts."""

    result_factory = GuardrailResult
    type: Literal["WorkflowGuard"] = "WorkflowGuard"

    guardrails: tuple[IGuardrail, ...] = Field(
        min_length=1, frozen=True, exclude=True
    )
    drivers: frozenset[StrictStr] | None = Field(
        default=None, min_length=1, frozen=True
    )

    def policies_for(
        self, context: IGuardrailContext
    ) -> tuple[IGuardrail, ...]:
        if not isinstance(context, IWorkflowGuardrailContext):
            return ()
        if self.drivers is not None and context.driver not in self.drivers:
            return ()
        return self.guardrails
