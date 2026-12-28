"""Policy inputs for model provider operations."""

from .IGuardrailContext import IGuardrailContext


class IModelProviderGuardrailContext(IGuardrailContext):
    """Policy inputs for model provider operations."""

    provider_name: str
    capability: str
    model_name: str | None
