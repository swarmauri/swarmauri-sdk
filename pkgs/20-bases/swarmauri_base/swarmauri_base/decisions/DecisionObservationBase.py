"""A point-in-time view of the actions a host is willing to consider."""

from typing import Literal, Self
from pydantic import ConfigDict
from swarmauri_core.decisions import IDecisionObservation, IDecision
from swarmauri_base.ComponentBase import ComponentBase, ResourceTypes
from swarmauri_base._record_fields import bind_fields, identity


@ComponentBase.register_model()
class DecisionObservationBase(IDecisionObservation, ComponentBase):
    """A point-in-time view of the actions a host is willing to consider."""

    model_config = ConfigDict(
        frozen=True, extra="forbid", arbitrary_types_allowed=True
    )
    type: Literal["DecisionObservationBase"] = "DecisionObservationBase"
    resource: Literal["DecisionObservation"] = (
        ResourceTypes.DECISION_OBSERVATION.value
    )
    task_id: str
    objective: str
    states: tuple[tuple[str, str], ...]
    allowed: tuple[IDecision, ...]
    answers: tuple[tuple[str, str], ...] = ()
    instructions: tuple[str, ...] = ()
    results: tuple[tuple[str, str], ...] = ()

    def __init__(self, *args, **data):
        bind_fields(IDecisionObservation, args, data)
        super().__init__(**data)

    def to_payload(self) -> dict[str, object]:
        return {
            "task_id": self.task_id,
            "objective": self.objective,
            "states": self.states,
            "allowed": tuple(item.to_payload() for item in self.allowed),
            "answers": self.answers,
            "instructions": self.instructions,
            "results": self.results,
        }

    def revised(self, **changes: object) -> Self:
        fields = {key: getattr(self, key) for key in type(self).model_fields}
        return type(self)(**(fields | changes))

    def __eq__(self, other):
        return type(self) is type(other) and identity(
            IDecisionObservation, self
        ) == identity(IDecisionObservation, other)

    def __hash__(self):
        return hash(identity(IDecisionObservation, self))
