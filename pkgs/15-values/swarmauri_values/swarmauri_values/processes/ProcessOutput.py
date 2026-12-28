"""Return a bounded page of output and its continuation cursor."""

from typing import Self

from pydantic import BaseModel, ConfigDict, Field
from swarmauri_core.processes import IProcessOutput

from swarmauri_values._record_fields import bind_fields, identity

from .ProcessEvent import ProcessEvent


class ProcessOutput(IProcessOutput, BaseModel):
    """Return a bounded page of output and its continuation cursor."""

    model_config = ConfigDict(
        frozen=True, extra="forbid", arbitrary_types_allowed=True
    )
    events: tuple[ProcessEvent, ...] = Field(default_factory=tuple)
    cursor: int = 0
    truncated: bool = False

    def __init__(self, *args, **data):
        bind_fields(IProcessOutput, args, data)
        super().__init__(**data)

    def to_payload(self) -> dict[str, object]:
        return {
            "events": tuple(item.to_payload() for item in self.events),
            "cursor": self.cursor,
            "truncated": self.truncated,
        }

    def revised(self, **changes: object) -> Self:
        fields = {key: getattr(self, key) for key in type(self).model_fields}
        return type(self)(**(fields | changes))

    def __eq__(self, other):
        return type(self) is type(other) and identity(
            IProcessOutput, self
        ) == identity(IProcessOutput, other)

    def __hash__(self):
        return hash(identity(IProcessOutput, self))
