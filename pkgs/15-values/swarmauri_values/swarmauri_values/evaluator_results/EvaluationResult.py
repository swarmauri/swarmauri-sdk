"""Preserve nested results and their coverage, measurements and verdict."""

from typing import Literal, Self

from pydantic import BaseModel, ConfigDict, Field
from swarmauri_core.evaluator_results import (
    IEvaluationResult,
    Verdict,
)

from swarmauri_values._record_fields import bind_fields, identity

from .CheckResult import CheckResult
from .EvaluationContext import EvaluationContext


class EvaluationResult(IEvaluationResult, BaseModel):
    """Preserve nested results and their coverage, measurements and verdict."""

    model_config = ConfigDict(
        frozen=True, extra="forbid", arbitrary_types_allowed=True
    )
    context: EvaluationContext
    verdict: Verdict
    children: tuple[CheckResult | Self, ...]
    counts: dict[str, int]
    coverage: float | None
    measurements: dict[str, float] = Field(default_factory=dict)
    units: dict[str, str] = Field(default_factory=dict)
    score: float | None = None
    scale: str | None = None
    schema_version: Literal[1] = 1

    def __init__(self, *args, **data):
        bind_fields(IEvaluationResult, args, data)
        super().__init__(**data)

    def to_payload(self) -> dict[str, object]:
        return {
            "context": self.context.to_payload(),
            "verdict": self.verdict,
            "children": tuple(child.to_payload() for child in self.children),
            "counts": dict(self.counts),
            "coverage": self.coverage,
            "measurements": dict(self.measurements),
            "units": dict(self.units),
            "score": self.score,
            "scale": self.scale,
            "schema_version": self.schema_version,
        }

    def revised(self, **changes: object) -> Self:
        fields = {key: getattr(self, key) for key in type(self).model_fields}
        return type(self)(**(fields | changes))

    def __eq__(self, other):
        return type(self) is type(other) and identity(
            IEvaluationResult, self
        ) == identity(IEvaluationResult, other)

    def __hash__(self):
        return hash(identity(IEvaluationResult, self))
