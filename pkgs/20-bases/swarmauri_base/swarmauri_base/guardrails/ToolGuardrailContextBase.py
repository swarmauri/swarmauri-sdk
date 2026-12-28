"""Policy inputs for tool operations."""

from typing import Literal
from swarmauri_core.guardrails import IToolGuardrailContext
from swarmauri_base.ComponentBase import ComponentBase, ResourceTypes
from .GuardrailContextBase import GuardrailContextBase


@ComponentBase.register_model()
class ToolGuardrailContextBase(IToolGuardrailContext, GuardrailContextBase):
    """Policy inputs for tool operations."""

    type: Literal["ToolGuardrailContextBase"] = "ToolGuardrailContextBase"
    resource: Literal["ToolGuardrailContext"] = (
        ResourceTypes.TOOL_GUARDRAIL_CONTEXT.value
    )
    tool_name: str
    call_id: str | None = None

    _context_fields = ("tool_name", "call_id")

    def _project_metadata(self) -> None:
        object.__setattr__(
            self,
            "metadata",
            {
                **self.metadata,
                "tool_name": self.tool_name,
                "call_id": self.call_id,
            },
        )
