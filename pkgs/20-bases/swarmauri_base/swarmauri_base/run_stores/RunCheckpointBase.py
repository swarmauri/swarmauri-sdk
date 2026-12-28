"""An opaque serialized run and its optimistic concurrency revision."""

from typing import Literal, Self
from pydantic import ConfigDict
from swarmauri_core.run_stores import IRunCheckpoint
from swarmauri_base.ComponentBase import ComponentBase, ResourceTypes
from swarmauri_base._record_fields import bind_fields, identity


@ComponentBase.register_model()
class RunCheckpointBase(IRunCheckpoint, ComponentBase):
    """An opaque serialized run and its optimistic concurrency revision."""

    model_config = ConfigDict(
        frozen=True, extra="forbid", arbitrary_types_allowed=True
    )
    type: Literal["RunCheckpointBase"] = "RunCheckpointBase"
    resource: Literal["RunCheckpoint"] = ResourceTypes.RUN_CHECKPOINT.value
    run_id: str
    revision: int
    payload: str

    def __init__(self, *args, **data):
        bind_fields(IRunCheckpoint, args, data)
        super().__init__(**data)

    def to_payload(self) -> dict[str, object]:
        return {
            "run_id": self.run_id,
            "revision": self.revision,
            "payload": self.payload,
        }

    def revised(self, **changes: object) -> Self:
        fields = {key: getattr(self, key) for key in type(self).model_fields}
        return type(self)(**(fields | changes))

    def __eq__(self, other):
        return type(self) is type(other) and identity(
            IRunCheckpoint, self
        ) == identity(IRunCheckpoint, other)

    def __hash__(self):
        return hash(identity(IRunCheckpoint, self))
