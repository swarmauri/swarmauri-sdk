"""Policy inputs for model operations."""

from typing import Literal
from swarmauri_core.guardrails import IModelGuardrailContext
from swarmauri_base.ComponentBase import ComponentBase, ResourceTypes
from .GuardrailContextBase import GuardrailContextBase


@ComponentBase.register_model()
class ModelGuardrailContextBase(IModelGuardrailContext, GuardrailContextBase):
    """Policy inputs for model operations."""

    type: Literal["ModelGuardrailContextBase"] = "ModelGuardrailContextBase"
    resource: Literal["ModelGuardrailContext"] = (
        ResourceTypes.MODEL_GUARDRAIL_CONTEXT.value
    )
    model_name: str | None = None

    _context_fields = ("model_name",)

    def _project_metadata(self) -> None:
        object.__setattr__(
            self, "metadata", {**self.metadata, "model": self.model_name}
        )
