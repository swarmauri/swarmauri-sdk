"""A pipeline dispatch with its configured execution mode."""

from swarmauri_core.guardrails import IPipelineGuardrailContext
from .GuardrailContext import GuardrailContext


class PipelineGuardrailContext(IPipelineGuardrailContext, GuardrailContext):
    """A pipeline dispatch with its configured execution mode."""

    pipeline_id: str
    task_count: int
    parallel: bool = False

    _context_fields = ("pipeline_id", "task_count", "parallel")
