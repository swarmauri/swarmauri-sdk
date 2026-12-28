"""Preserve nested results and their coverage, measurements and verdict."""

from typing import Literal, Self
from pydantic import ConfigDict, Field
from swarmauri_core.evaluator_results import (
    IEvaluationResult,
    IEvaluationContext,
    ICheckResult,
    Verdict,
)
from swarmauri_base.ComponentBase import ComponentBase, ResourceTypes
from swarmauri_base._record_fields import bind_fields, identity


@ComponentBase.register_model()
class EvaluationResultBase(IEvaluationResult, ComponentBase):
    """Preserve nested results and their coverage, measurements and verdict."""

    model_config = ConfigDict(
        frozen=True, extra="forbid", arbitrary_types_allowed=True
    )
    type: Literal["EvaluationResultBase"] = "EvaluationResultBase"
    resource: Literal["EvaluationResult"] = (
        ResourceTypes.EVALUATION_RESULT.value
    )
    context: IEvaluationContext
    verdict: Verdict
    children: tuple[ICheckResult | IEvaluationResult, ...]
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
