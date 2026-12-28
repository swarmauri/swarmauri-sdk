from typing import Literal

from pydantic import Field, StrictStr
from swarmauri_base.ComponentBase import ComponentBase
from swarmauri_base.guards import GuardBase
from swarmauri_standard.records.guardrails import GuardrailResult
from swarmauri_core.guardrails import (
    IGuardrail,
    IGuardrailContext,
    IModelProviderGuardrailContext,
)


@ComponentBase.register_type(GuardBase, "ModelProviderGuard")
class ModelProviderGuard(GuardBase):
    """Apply modelprovider policies to matching contexts."""

    result_factory = GuardrailResult
    type: Literal["ModelProviderGuard"] = "ModelProviderGuard"

    guardrails: tuple[IGuardrail, ...] = Field(
        min_length=1, frozen=True, exclude=True
    )
    provider_names: frozenset[StrictStr] | None = Field(
        default=None, min_length=1, frozen=True
    )

    def policies_for(
        self, context: IGuardrailContext
    ) -> tuple[IGuardrail, ...]:
        if not isinstance(context, IModelProviderGuardrailContext):
            return ()
        if (
            self.provider_names is not None
            and context.provider_name not in self.provider_names
        ):
            return ()
        return self.guardrails
