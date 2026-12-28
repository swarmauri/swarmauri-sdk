from typing import Literal

from pydantic import Field, StrictStr
from swarmauri_base.ComponentBase import ComponentBase
from swarmauri_base.guards import GuardBase
from swarmauri_standard.records.guardrails import GuardrailResult
from swarmauri_core.guardrails import (
    IGuardrail,
    IGuardrailContext,
    IModelGuardrailContext,
)


@ComponentBase.register_type(GuardBase, "ModelGuard")
class ModelGuard(GuardBase):
    """Apply model policies to matching contexts."""

    result_factory = GuardrailResult
    type: Literal["ModelGuard"] = "ModelGuard"

    guardrails: tuple[IGuardrail, ...] = Field(
        min_length=1, frozen=True, exclude=True
    )
    model_names: frozenset[StrictStr] | None = Field(
        default=None, min_length=1, frozen=True
    )

    def policies_for(
        self, context: IGuardrailContext
    ) -> tuple[IGuardrail, ...]:
        if not isinstance(context, IModelGuardrailContext):
            return ()
        if (
            self.model_names is not None
            and context.model_name not in self.model_names
        ):
            return ()
        return self.guardrails
