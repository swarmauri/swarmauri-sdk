from typing import Literal

from pydantic import Field, StrictStr
from swarmauri_base.ComponentBase import ComponentBase
from swarmauri_base.guards import GuardBase
from swarmauri_standard.records.guardrails import GuardrailResult
from swarmauri_core.guardrails import (
    IGuardrail,
    IAgentGuardrailContext,
    IGuardrailContext,
)


@ComponentBase.register_type(GuardBase, "AgentGuard")
class AgentGuard(GuardBase):
    """Apply agent policies to matching contexts."""

    result_factory = GuardrailResult
    type: Literal["AgentGuard"] = "AgentGuard"

    guardrails: tuple[IGuardrail, ...] = Field(
        min_length=1, frozen=True, exclude=True
    )
    agent_ids: frozenset[StrictStr] | None = Field(
        default=None, min_length=1, frozen=True
    )

    def policies_for(
        self, context: IGuardrailContext
    ) -> tuple[IGuardrail, ...]:
        if not isinstance(context, IAgentGuardrailContext):
            return ()
        if (
            self.agent_ids is not None
            and context.agent_id not in self.agent_ids
        ):
            return ()
        return self.guardrails
