"""Record the outcome of a single criterion."""

from typing import Literal, Self
from pydantic import ConfigDict
from swarmauri_core.evaluator_results import (
    ICheckResult,
    IExpectation,
    IEvaluationObservation,
    IFinding,
    Outcome,
)
from swarmauri_base.ComponentBase import ComponentBase, ResourceTypes
from swarmauri_base._record_fields import bind_fields, identity


@ComponentBase.register_model()
class CheckResultBase(ICheckResult, ComponentBase):
    """Record the outcome of a single criterion."""

    model_config = ConfigDict(
        frozen=True, extra="forbid", arbitrary_types_allowed=True
    )
    type: Literal["CheckResultBase"] = "CheckResultBase"
    resource: Literal["CheckResult"] = ResourceTypes.CHECK_RESULT.value
    criterion: IExpectation
    outcome: Outcome
    reason: str
    observation: IEvaluationObservation
    finding: IFinding | None = None

    def __init__(self, *args, **data):
        bind_fields(ICheckResult, args, data)
        super().__init__(**data)

    def to_payload(self) -> dict[str, object]:
        return {
            "criterion": self.criterion.to_payload(),
            "outcome": self.outcome,
            "reason": self.reason,
            "observation": self.observation.to_payload(),
            "finding": self.finding.to_payload()
            if self.finding is not None
            else None,
        }

    def revised(self, **changes: object) -> Self:
        fields = {key: getattr(self, key) for key in type(self).model_fields}
        return type(self)(**(fields | changes))

    def __eq__(self, other):
        return type(self) is type(other) and identity(
            ICheckResult, self
        ) == identity(ICheckResult, other)

    def __hash__(self):
        return hash(identity(ICheckResult, self))
