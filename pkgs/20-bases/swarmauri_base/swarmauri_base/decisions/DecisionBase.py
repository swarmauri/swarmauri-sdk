"""Propose a task transition or a transition for one named binding."""

from typing import Literal, Self
from pydantic import ConfigDict
from swarmauri_core.decisions import IDecision
from swarmauri_core.decisions.models import Action
from swarmauri_base.ComponentBase import ComponentBase, ResourceTypes
from swarmauri_base._record_fields import bind_fields, identity


@ComponentBase.register_model()
class DecisionBase(IDecision, ComponentBase):
    """Propose a task transition or a transition for one named binding."""

    model_config = ConfigDict(
        frozen=True, extra="forbid", arbitrary_types_allowed=True
    )
    type: Literal["DecisionBase"] = "DecisionBase"
    resource: Literal["Decision"] = ResourceTypes.DECISION.value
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
