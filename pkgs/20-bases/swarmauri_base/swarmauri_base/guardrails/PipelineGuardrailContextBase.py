"""A pipeline dispatch with its configured execution mode."""

from typing import Literal
from swarmauri_core.guardrails import IPipelineGuardrailContext
from swarmauri_base.ComponentBase import ComponentBase, ResourceTypes
from .GuardrailContextBase import GuardrailContextBase


@ComponentBase.register_model()
class PipelineGuardrailContextBase(
    IPipelineGuardrailContext, GuardrailContextBase
):
    """A pipeline dispatch with its configured execution mode."""

    type: Literal["PipelineGuardrailContextBase"] = (
        "PipelineGuardrailContextBase"
    )
    resource: Literal["PipelineGuardrailContext"] = (
        ResourceTypes.PIPELINE_GUARDRAIL_CONTEXT.value
    )
    pipeline_id: str
    task_count: int
    parallel: bool = False

    _context_fields = ("pipeline_id", "task_count", "parallel")
