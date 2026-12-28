"""Pair an observed value with its evidence."""

from typing import Literal, Self
from pydantic import ConfigDict
from swarmauri_core.evaluator_results import IEvaluationObservation, IEvidence
from swarmauri_base.ComponentBase import ComponentBase, ResourceTypes
from swarmauri_base._record_fields import bind_fields, identity


@ComponentBase.register_model()
class EvaluationObservationBase(IEvaluationObservation, ComponentBase):
    """Pair an observed value with its evidence."""

    model_config = ConfigDict(
        frozen=True, extra="forbid", arbitrary_types_allowed=True
    )
    type: Literal["EvaluationObservationBase"] = "EvaluationObservationBase"
    resource: Literal["EvaluationObservation"] = (
        ResourceTypes.EVALUATION_OBSERVATION.value
    )
    value: str
    evidence: IEvidence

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
