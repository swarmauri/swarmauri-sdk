"""Bind one evaluation to its policy, scope and run."""

from typing import Self

from pydantic import BaseModel, ConfigDict, Field
from swarmauri_core.evaluator_results import IEvaluationContext

from swarmauri_values._record_fields import bind_fields, identity

from .SubjectRef import SubjectRef


class EvaluationContext(IEvaluationContext, BaseModel):
    """Bind one evaluation to its policy, scope and run."""

    model_config = ConfigDict(
        frozen=True, extra="forbid", arbitrary_types_allowed=True
    )
    subject: SubjectRef
    scope: str
    policy: str
    run_id: str
    versions: dict[str, str] = Field(default_factory=dict)
    baseline_id: str | None = None

    def __init__(self, *args, **data):
        bind_fields(IEvaluationContext, args, data)
        super().__init__(**data)

    def to_payload(self) -> dict[str, object]:
        return {
            "subject": self.subject.to_payload(),
            "scope": self.scope,
            "policy": self.policy,
            "run_id": self.run_id,
            "versions": dict(self.versions),
            "baseline_id": self.baseline_id,
        }

    def revised(self, **changes: object) -> Self:
        fields = {key: getattr(self, key) for key in type(self).model_fields}
        return type(self)(**(fields | changes))

    def __eq__(self, other):
        return type(self) is type(other) and identity(
            IEvaluationContext, self
        ) == identity(IEvaluationContext, other)

    def __hash__(self):
        return hash(identity(IEvaluationContext, self))
