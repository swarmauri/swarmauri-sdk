"""Report output bytes or the final process outcome."""

from typing import Literal, Self
from pydantic import ConfigDict
from swarmauri_core.processes import IProcessEvent
from swarmauri_base.ComponentBase import ComponentBase, ResourceTypes
from swarmauri_base._record_fields import bind_fields, identity


@ComponentBase.register_model()
class ProcessEventBase(IProcessEvent, ComponentBase):
    """Report output bytes or the final process outcome."""

    model_config = ConfigDict(
        frozen=True, extra="forbid", arbitrary_types_allowed=True
    )
    type: Literal["ProcessEventBase"] = "ProcessEventBase"
    resource: Literal["ProcessEvent"] = ResourceTypes.PROCESS_EVENT.value
    sequence: int
    kind: Literal["stdout", "stderr", "exit"]
    data: bytes = b""
    exit_code: int | None = None
    outcome: Literal["exited", "cancelled", "timed_out"] | None = None

    def __init__(self, *args, **data):
        bind_fields(IProcessEvent, args, data)
        super().__init__(**data)

    def to_payload(self) -> dict[str, object]:
        return {
            "sequence": self.sequence,
            "kind": self.kind,
            "data": self.data,
            "exit_code": self.exit_code,
            "outcome": self.outcome,
        }

    def revised(self, **changes: object) -> Self:
        fields = {key: getattr(self, key) for key in type(self).model_fields}
        return type(self)(**(fields | changes))

    def __eq__(self, other):
        return type(self) is type(other) and identity(
            IProcessEvent, self
        ) == identity(IProcessEvent, other)

    def __hash__(self):
        return hash(identity(IProcessEvent, self))
