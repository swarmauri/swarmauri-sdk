"""Policy inputs for model provider operations."""

from swarmauri_core.guardrails import IModelProviderGuardrailContext
from .GuardrailContext import GuardrailContext


class ModelProviderGuardrailContext(
    IModelProviderGuardrailContext, GuardrailContext
):
    """Policy inputs for model provider operations."""

    provider_name: str
    capability: str
    model_name: str | None = None

    _context_fields = ("provider_name", "capability", "model_name")
