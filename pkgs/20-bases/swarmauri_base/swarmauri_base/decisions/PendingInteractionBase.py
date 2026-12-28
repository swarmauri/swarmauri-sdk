"""A single-use question associated with one execution boundary."""

from typing import Literal, Self
from pydantic import ConfigDict
from swarmauri_core.decisions import IPendingInteraction, IDecision
from swarmauri_base.ComponentBase import ComponentBase, ResourceTypes
from swarmauri_base._record_fields import bind_fields, identity


@ComponentBase.register_model()
class PendingInteractionBase(IPendingInteraction, ComponentBase):
    """A single-use question associated with one execution boundary."""

    model_config = ConfigDict(
        frozen=True, extra="forbid", arbitrary_types_allowed=True
    )
    type: Literal["PendingInteractionBase"] = "PendingInteractionBase"
    resource: Literal["PendingInteraction"] = (
        ResourceTypes.PENDING_INTERACTION.value
    )
    interaction_id: str
    decision: IDecision
    execution_id: str | None = None
    revision: int | None = None

    def __init__(self, *args, **data):
        bind_fields(IPendingInteraction, args, data)
        super().__init__(**data)

    def to_payload(self) -> dict[str, object]:
        return {
            "interaction_id": self.interaction_id,
            "decision": self.decision.to_payload(),
            "execution_id": self.execution_id,
            "revision": self.revision,
        }

    def revised(self, **changes: object) -> Self:
        fields = {key: getattr(self, key) for key in type(self).model_fields}
        return type(self)(**(fields | changes))

    def __eq__(self, other):
        return type(self) is type(other) and identity(
            IPendingInteraction, self
        ) == identity(IPendingInteraction, other)

    def __hash__(self):
        return hash(identity(IPendingInteraction, self))
