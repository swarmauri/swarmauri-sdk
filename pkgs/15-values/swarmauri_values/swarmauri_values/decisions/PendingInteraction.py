"""A single-use question associated with one execution boundary."""

from typing import Self

from pydantic import BaseModel, ConfigDict
from swarmauri_core.decisions import IPendingInteraction

from swarmauri_values._record_fields import bind_fields, identity

from .Decision import Decision


class PendingInteraction(IPendingInteraction, BaseModel):
    """A single-use question associated with one execution boundary."""

    model_config = ConfigDict(
        frozen=True, extra="forbid", arbitrary_types_allowed=True
    )
    interaction_id: str
    decision: Decision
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
