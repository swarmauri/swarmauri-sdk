"""Policy inputs for model operations."""

from swarmauri_core.guardrails import IModelGuardrailContext
from .GuardrailContext import GuardrailContext


class ModelGuardrailContext(IModelGuardrailContext, GuardrailContext):
    """Policy inputs for model operations."""

    model_name: str | None = None

    _context_fields = ("model_name",)

    def _project_metadata(self) -> None:
        object.__setattr__(
            self, "metadata", {**self.metadata, "model": self.model_name}
        )
