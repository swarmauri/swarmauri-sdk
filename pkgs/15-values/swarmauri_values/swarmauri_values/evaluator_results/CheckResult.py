"""Record the outcome of a single criterion."""

from typing import Self

from pydantic import BaseModel, ConfigDict
from swarmauri_core.evaluator_results import (
    ICheckResult,
    Outcome,
)

from swarmauri_values._record_fields import bind_fields, identity

from .EvaluationObservation import EvaluationObservation
from .Expectation import Expectation
from .Finding import Finding


class CheckResult(ICheckResult, BaseModel):
    """Record the outcome of a single criterion."""

    model_config = ConfigDict(
        frozen=True, extra="forbid", arbitrary_types_allowed=True
    )
    criterion: Expectation
    outcome: Outcome
    reason: str
    observation: EvaluationObservation
    finding: Finding | None = None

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
