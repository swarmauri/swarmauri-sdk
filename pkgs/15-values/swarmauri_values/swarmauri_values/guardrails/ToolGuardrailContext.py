"""Policy inputs for tool operations."""

from swarmauri_core.guardrails import IToolGuardrailContext
from .GuardrailContext import GuardrailContext


class ToolGuardrailContext(IToolGuardrailContext, GuardrailContext):
    """Policy inputs for tool operations."""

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
