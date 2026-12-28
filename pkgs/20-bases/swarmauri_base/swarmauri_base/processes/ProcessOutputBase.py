"""Return a bounded page of output and its continuation cursor."""

from typing import Literal, Self
from pydantic import ConfigDict, Field
from swarmauri_core.processes import IProcessOutput, IProcessEvent
from swarmauri_base.ComponentBase import ComponentBase, ResourceTypes
from swarmauri_base._record_fields import bind_fields, identity


@ComponentBase.register_model()
class ProcessOutputBase(IProcessOutput, ComponentBase):
    """Return a bounded page of output and its continuation cursor."""

    model_config = ConfigDict(
        frozen=True, extra="forbid", arbitrary_types_allowed=True
    )
    type: Literal["ProcessOutputBase"] = "ProcessOutputBase"
    resource: Literal["ProcessOutput"] = ResourceTypes.PROCESS_OUTPUT.value
    events: tuple[IProcessEvent, ...] = Field(default_factory=tuple)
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
