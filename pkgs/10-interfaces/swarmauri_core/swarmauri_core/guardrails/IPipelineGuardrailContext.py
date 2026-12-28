"""A pipeline dispatch with its configured execution mode."""

from .IGuardrailContext import IGuardrailContext


class IPipelineGuardrailContext(IGuardrailContext):
    """A pipeline dispatch with its configured execution mode."""

    pipeline_id: str
    task_count: int
    parallel: bool
