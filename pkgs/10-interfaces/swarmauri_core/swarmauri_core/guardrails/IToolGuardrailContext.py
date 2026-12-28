"""Policy inputs for tool operations."""

from .IGuardrailContext import IGuardrailContext


class IToolGuardrailContext(IGuardrailContext):
    """Policy inputs for tool operations."""

    tool_name: str
    call_id: str | None
