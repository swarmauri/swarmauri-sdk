from typing import Literal

from pydantic import Field, StrictStr
from swarmauri_base.ComponentBase import ComponentBase
from swarmauri_base.guards import GuardBase
from swarmauri_core.guardrails import (
    GuardrailContext,
    IGuardrail,
    ModelProviderGuardrailContext,
)


@ComponentBase.register_type(GuardBase, "ModelProviderGuard")
class ModelProviderGuard(GuardBase):
    """Apply modelprovider policies to matching contexts."""

    type: Literal["ModelProviderGuard"] = "ModelProviderGuard"

    guardrails: tuple[IGuardrail, ...] = Field(
        min_length=1, frozen=True, exclude=True
    )
    provider_names: frozenset[StrictStr] | None = Field(
        default=None, min_length=1, frozen=True
    )

    def policies_for(
        self, context: GuardrailContext
    ) -> tuple[IGuardrail, ...]:
        if not isinstance(context, ModelProviderGuardrailContext):
            return ()
        if (
            self.provider_names is not None
            and context.provider_name not in self.provider_names
        ):
            return ()
        return self.guardrails
