"""A driver step for a checkpointed execution."""

from typing import Literal
from swarmauri_core.guardrails import IWorkflowGuardrailContext
from swarmauri_base.ComponentBase import ComponentBase, ResourceTypes
from .GuardrailContextBase import GuardrailContextBase


@ComponentBase.register_model()
class WorkflowGuardrailContextBase(
    IWorkflowGuardrailContext, GuardrailContextBase
):
    """A driver step for a checkpointed execution."""

    type: Literal["WorkflowGuardrailContextBase"] = (
        "WorkflowGuardrailContextBase"
    )
    resource: Literal["WorkflowGuardrailContext"] = (
        ResourceTypes.WORKFLOW_GUARDRAIL_CONTEXT.value
    )
    execution_id: str
    driver: str
    revision: int

    _context_fields = ("execution_id", "driver", "revision")
