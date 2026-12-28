"""Policy inputs for model operations."""

from .IGuardrailContext import IGuardrailContext


class IModelGuardrailContext(IGuardrailContext):
    """Policy inputs for model operations."""

    model_name: str | None
