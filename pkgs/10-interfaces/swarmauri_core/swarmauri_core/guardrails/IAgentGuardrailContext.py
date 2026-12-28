"""Policy inputs for agent operations."""

from .IGuardrailContext import IGuardrailContext


class IAgentGuardrailContext(IGuardrailContext):
    """Policy inputs for agent operations."""

    agent_id: str | None
    run_id: str | None
    iteration: int | None
    elapsed_seconds: float | None
