"""A driver step for a checkpointed execution."""

from swarmauri_core.guardrails import IWorkflowGuardrailContext
from .GuardrailContext import GuardrailContext


class WorkflowGuardrailContext(IWorkflowGuardrailContext, GuardrailContext):
    """A driver step for a checkpointed execution."""

    execution_id: str
    driver: str
    revision: int

    _context_fields = ("execution_id", "driver", "revision")
