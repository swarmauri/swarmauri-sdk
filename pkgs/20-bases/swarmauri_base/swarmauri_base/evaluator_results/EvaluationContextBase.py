"""Bind one evaluation to its policy, scope and run."""

from typing import Literal, Self
from pydantic import ConfigDict, Field
from swarmauri_core.evaluator_results import IEvaluationContext, ISubjectRef
from swarmauri_base.ComponentBase import ComponentBase, ResourceTypes
from swarmauri_base._record_fields import bind_fields, identity


@ComponentBase.register_model()
class EvaluationContextBase(IEvaluationContext, ComponentBase):
    """Bind one evaluation to its policy, scope and run."""

    model_config = ConfigDict(
        frozen=True, extra="forbid", arbitrary_types_allowed=True
    )
    type: Literal["EvaluationContextBase"] = "EvaluationContextBase"
    resource: Literal["EvaluationContext"] = (
        ResourceTypes.EVALUATION_CONTEXT.value
    )
    subject: ISubjectRef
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
