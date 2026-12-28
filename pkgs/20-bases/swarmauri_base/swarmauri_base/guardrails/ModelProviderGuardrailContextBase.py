"""Policy inputs for model provider operations."""

from typing import Literal
from swarmauri_core.guardrails import IModelProviderGuardrailContext
from swarmauri_base.ComponentBase import ComponentBase, ResourceTypes
from .GuardrailContextBase import GuardrailContextBase


@ComponentBase.register_model()
class ModelProviderGuardrailContextBase(
    IModelProviderGuardrailContext, GuardrailContextBase
):
    """Policy inputs for model provider operations."""

    type: Literal["ModelProviderGuardrailContextBase"] = (
        "ModelProviderGuardrailContextBase"
    )
    resource: Literal["ModelProviderGuardrailContext"] = (
        ResourceTypes.MODEL_PROVIDER_GUARDRAIL_CONTEXT.value
    )
    provider_name: str
    capability: str
    model_name: str | None = None

    _context_fields = ("provider_name", "capability", "model_name")
