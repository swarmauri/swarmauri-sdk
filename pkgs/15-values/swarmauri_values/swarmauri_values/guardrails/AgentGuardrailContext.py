"""Policy inputs for agent operations."""

from swarmauri_core.guardrails import IAgentGuardrailContext
from .GuardrailContext import GuardrailContext


class AgentGuardrailContext(IAgentGuardrailContext, GuardrailContext):
    """Policy inputs for agent operations."""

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
