"""Describe cooperative control supported by an execution driver."""

from typing import Literal, Self
from pydantic import ConfigDict
from swarmauri_core.executions import IExecutionCapabilities
from swarmauri_base.ComponentBase import ComponentBase, ResourceTypes
from swarmauri_base._record_fields import bind_fields, identity


@ComponentBase.register_model()
class ExecutionCapabilitiesBase(IExecutionCapabilities, ComponentBase):
    """Describe cooperative control supported by an execution driver."""

    model_config = ConfigDict(
        frozen=True, extra="forbid", arbitrary_types_allowed=True
    )
    type: Literal["ExecutionCapabilitiesBase"] = "ExecutionCapabilitiesBase"
    resource: Literal["ExecutionCapabilities"] = (
        ResourceTypes.EXECUTION_CAPABILITIES.value
    )
    pause: bool = True
    resume: bool = True
    stop: bool = True

    def __init__(self, *args, **data):
        bind_fields(IExecutionCapabilities, args, data)
        super().__init__(**data)

    def to_payload(self) -> dict[str, object]:
        return {
            "pause": self.pause,
            "resume": self.resume,
            "stop": self.stop,
        }

    def revised(self, **changes: object) -> Self:
        fields = {key: getattr(self, key) for key in type(self).model_fields}
        return type(self)(**(fields | changes))

    def __eq__(self, other):
        return type(self) is type(other) and identity(
            IExecutionCapabilities, self
        ) == identity(IExecutionCapabilities, other)

    def __hash__(self):
        return hash(identity(IExecutionCapabilities, self))
