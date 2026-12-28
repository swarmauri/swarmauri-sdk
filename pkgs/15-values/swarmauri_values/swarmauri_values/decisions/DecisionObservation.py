"""A point-in-time view of the actions a host is willing to consider."""

from typing import Self

from pydantic import BaseModel, ConfigDict
from swarmauri_core.decisions import IDecisionObservation

from swarmauri_values._record_fields import bind_fields, identity

from .Decision import Decision


class DecisionObservation(IDecisionObservation, BaseModel):
    """A point-in-time view of the actions a host is willing to consider."""

    model_config = ConfigDict(
        frozen=True, extra="forbid", arbitrary_types_allowed=True
    )
    task_id: str
    objective: str
    states: tuple[tuple[str, str], ...]
    allowed: tuple[Decision, ...]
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
