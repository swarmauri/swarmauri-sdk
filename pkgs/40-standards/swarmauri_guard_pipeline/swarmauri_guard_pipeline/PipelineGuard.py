from typing import Literal

from pydantic import Field, StrictStr
from swarmauri_base.ComponentBase import ComponentBase
from swarmauri_base.guards import GuardBase
from swarmauri_standard.records.guardrails import GuardrailResult
from swarmauri_core.guardrails import (
    IGuardrail,
    IGuardrailContext,
    IPipelineGuardrailContext,
)


@ComponentBase.register_type(GuardBase, "PipelineGuard")
class PipelineGuard(GuardBase):
    """Apply pipeline policies to matching contexts."""

    result_factory = GuardrailResult
    type: Literal["PipelineGuard"] = "PipelineGuard"

    guardrails: tuple[IGuardrail, ...] = Field(
        min_length=1, frozen=True, exclude=True
    )
    pipeline_ids: frozenset[StrictStr] | None = Field(
        default=None, min_length=1, frozen=True
    )

    def policies_for(
        self, context: IGuardrailContext
    ) -> tuple[IGuardrail, ...]:
        if not isinstance(context, IPipelineGuardrailContext):
            return ()
        if (
            self.pipeline_ids is not None
            and context.pipeline_id not in self.pipeline_ids
        ):
            return ()
        return self.guardrails
