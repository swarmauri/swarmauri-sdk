"""Propose a task transition or a transition for one named binding."""

from typing import Self

from pydantic import BaseModel, ConfigDict
from swarmauri_core.decisions import IDecision
from swarmauri_core.decisions.models import Action

from swarmauri_values._record_fields import bind_fields, identity


class Decision(IDecision, BaseModel):
    """Propose a task transition or a transition for one named binding."""

    model_config = ConfigDict(
        frozen=True, extra="forbid", arbitrary_types_allowed=True
    )
    action: Action
    target: str = ""
    question: str = ""
    driver: str = ""

    def __init__(self, *args, **data):
        bind_fields(IDecision, args, data)
        super().__init__(**data)

    def to_payload(self) -> dict[str, object]:
        return {
            "action": self.action,
            "target": self.target,
            "question": self.question,
            "driver": self.driver,
        }

    def revised(self, **changes: object) -> Self:
        fields = {key: getattr(self, key) for key in type(self).model_fields}
        return type(self)(**(fields | changes))

    def __eq__(self, other):
        return type(self) is type(other) and identity(
            IDecision, self
        ) == identity(IDecision, other)

    def __hash__(self):
        return hash(identity(IDecision, self))
