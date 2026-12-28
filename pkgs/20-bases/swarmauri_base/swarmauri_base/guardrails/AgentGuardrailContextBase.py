"""Policy inputs for agent operations."""

from typing import Literal
from swarmauri_core.guardrails import IAgentGuardrailContext
from swarmauri_base.ComponentBase import ComponentBase, ResourceTypes
from .GuardrailContextBase import GuardrailContextBase


@ComponentBase.register_model()
class AgentGuardrailContextBase(IAgentGuardrailContext, GuardrailContextBase):
    """Policy inputs for agent operations."""

    type: Literal["AgentGuardrailContextBase"] = "AgentGuardrailContextBase"
    resource: Literal["AgentGuardrailContext"] = (
        ResourceTypes.AGENT_GUARDRAIL_CONTEXT.value
    )
    agent_id: str | None = None
    run_id: str | None = None
    iteration: int | None = None
    elapsed_seconds: float | None = None

    _context_fields = ("agent_id", "run_id", "iteration", "elapsed_seconds")

    def _project_metadata(self) -> None:
        details = dict(self.metadata)
        if self.iteration is not None:
            details["iteration"] = self.iteration
        if self.elapsed_seconds is not None:
            details["elapsed_seconds"] = self.elapsed_seconds
        if self.run_id is not None:
            details["run_id"] = self.run_id
        object.__setattr__(self, "metadata", details)
