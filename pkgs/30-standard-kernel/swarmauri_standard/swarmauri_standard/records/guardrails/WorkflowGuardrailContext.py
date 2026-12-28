"""A driver step for a checkpointed execution."""

from typing import Literal
from swarmauri_base.ComponentBase import ComponentBase
from swarmauri_base.guardrails import WorkflowGuardrailContextBase


@ComponentBase.register_type(
    WorkflowGuardrailContextBase, "WorkflowGuardrailContext"
)
class WorkflowGuardrailContext(WorkflowGuardrailContextBase):
    """A driver step for a checkpointed execution."""

    type: Literal["WorkflowGuardrailContext"] = "WorkflowGuardrailContext"
