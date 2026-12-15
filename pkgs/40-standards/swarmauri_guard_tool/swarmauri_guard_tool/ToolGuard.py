from typing import Literal

from pydantic import Field, StrictStr
from swarmauri_base.ComponentBase import ComponentBase
from swarmauri_base.guards import GuardBase
from swarmauri_core.guardrails import (
    GuardrailContext,
    IGuardrail,
    ToolGuardrailContext,
)


@ComponentBase.register_type(GuardBase, "ToolGuard")
class ToolGuard(GuardBase):
    """Apply tool policies to matching contexts."""

    type: Literal["ToolGuard"] = "ToolGuard"

    guardrails: tuple[IGuardrail, ...] = Field(
        min_length=1, frozen=True, exclude=True
    )
    tool_names: frozenset[StrictStr] | None = Field(
        default=None, min_length=1, frozen=True
    )

    def policies_for(
        self, context: GuardrailContext
    ) -> tuple[IGuardrail, ...]:
        if not isinstance(context, ToolGuardrailContext):
            return ()
        if (
            self.tool_names is not None
            and context.tool_name not in self.tool_names
        ):
            return ()
        return self.guardrails
