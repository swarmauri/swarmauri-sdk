"""Pair an observed value with its evidence."""

from typing import Self

from pydantic import BaseModel, ConfigDict
from swarmauri_core.evaluator_results import IEvaluationObservation

from swarmauri_values._record_fields import bind_fields, identity

from .Evidence import Evidence


class EvaluationObservation(IEvaluationObservation, BaseModel):
    """Pair an observed value with its evidence."""

    model_config = ConfigDict(
        frozen=True, extra="forbid", arbitrary_types_allowed=True
    )
    value: str
    evidence: Evidence

    def __init__(self, *args, **data):
        bind_fields(IEvaluationObservation, args, data)
        super().__init__(**data)

    def to_payload(self) -> dict[str, object]:
        return {
            "value": self.value,
            "evidence": self.evidence.to_payload(),
        }

    def revised(self, **changes: object) -> Self:
        fields = {key: getattr(self, key) for key in type(self).model_fields}
        return type(self)(**(fields | changes))

    def __eq__(self, other):
        return type(self) is type(other) and identity(
            IEvaluationObservation, self
        ) == identity(IEvaluationObservation, other)

    def __hash__(self):
        return hash(identity(IEvaluationObservation, self))
