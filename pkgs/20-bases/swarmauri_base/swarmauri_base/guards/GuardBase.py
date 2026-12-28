from abc import abstractmethod
from typing import Type
from typing import ClassVar, Literal

from pydantic import ConfigDict, Field
from swarmauri_core.guardrails import (
    IGuardrailContext,
    IGuardrailResult,
    IGuardrail,
)
from swarmauri_core.guards import IGuard

from swarmauri_base.ComponentBase import ComponentBase, ResourceTypes
from swarmauri_base.guardrails.enforcement import enforce_all, evaluate_all


@ComponentBase.register_model()
class GuardBase(IGuard, ComponentBase):
    """Select policies once per check and deny missing bindings."""

    result_factory: ClassVar[Type[IGuardrailResult]]
    model_config = ConfigDict(extra="forbid")
    resource: Literal["Guard"] = Field(
        default=ResourceTypes.GUARD.value, frozen=True
    )
    type: Literal["GuardBase"] = "GuardBase"

    @abstractmethod
    def policies_for(
        self, context: IGuardrailContext
    ) -> tuple[IGuardrail, ...]:
        """Select the applicable guardrails in evaluation order."""

    def evaluate(self, context: IGuardrailContext) -> IGuardrailResult:
        return evaluate_all(
            self.policies_for(context),
            context,
            result_factory=self.result_factory,
        )

    def enforce(self, context: IGuardrailContext) -> None:
        enforce_all(
            self.policies_for(context),
            context,
            result_factory=self.result_factory,
        )

    async def aevaluate(self, context: IGuardrailContext) -> IGuardrailResult:
        return self.evaluate(context)

    async def aenforce(self, context: IGuardrailContext) -> None:
        self.enforce(context)
