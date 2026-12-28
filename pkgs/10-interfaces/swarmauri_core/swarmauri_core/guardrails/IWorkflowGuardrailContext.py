"""A driver step for a checkpointed execution."""

from .IGuardrailContext import IGuardrailContext


class IWorkflowGuardrailContext(IGuardrailContext):
    """A driver step for a checkpointed execution."""

    execution_id: str
    driver: str
    revision: int
