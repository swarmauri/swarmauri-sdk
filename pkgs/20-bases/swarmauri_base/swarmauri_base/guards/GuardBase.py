from abc import abstractmethod
from typing import Literal

from pydantic import ConfigDict, Field
from swarmauri_core.guardrails import (
    GuardrailContext,
    GuardrailResult,
    IGuardrail,
)
from swarmauri_core.guards import IGuard

from swarmauri_base.ComponentBase import ComponentBase, ResourceTypes
from swarmauri_base.guardrails.enforcement import enforce_all, evaluate_all


@ComponentBase.register_model()
class GuardBase(IGuard, ComponentBase):
    """Select policies once per check and deny missing bindings."""

    model_config = ConfigDict(extra="forbid")
    resource: Literal["Guard"] = Field(
        default=ResourceTypes.GUARD.value, frozen=True
    )
    type: Literal["GuardBase"] = "GuardBase"

    @abstractmethod
    def policies_for(
        self, context: GuardrailContext
    ) -> tuple[IGuardrail, ...]:
        """Select the applicable guardrails in evaluation order."""

    def evaluate(self, context: GuardrailContext) -> GuardrailResult:
        return evaluate_all(self.policies_for(context), context)

    def enforce(self, context: GuardrailContext) -> None:
        enforce_all(self.policies_for(context), context)
