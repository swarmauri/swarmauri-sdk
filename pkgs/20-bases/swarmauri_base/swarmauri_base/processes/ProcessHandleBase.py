"""Identify a process owned by one backend instance."""

from typing import Literal, Self
from pydantic import ConfigDict, Field
from swarmauri_core.processes import IProcessHandle
from swarmauri_base.ComponentBase import ComponentBase, ResourceTypes
from swarmauri_base._record_fields import bind_fields, identity


@ComponentBase.register_model()
class ProcessHandleBase(IProcessHandle, ComponentBase):
    """Identify a process owned by one backend instance."""

    model_config = ConfigDict(
        frozen=True, extra="forbid", arbitrary_types_allowed=True
    )
    type: Literal["ProcessHandleBase"] = "ProcessHandleBase"
    resource: Literal["ProcessHandle"] = ResourceTypes.PROCESS_HANDLE.value
    id: str = Field(...)

    def __init__(self, *args, **data):
        bind_fields(IProcessHandle, args, data)
        super().__init__(**data)

    def to_payload(self) -> dict[str, object]:
        return {
            "id": self.id,
        }

    def revised(self, **changes: object) -> Self:
        fields = {key: getattr(self, key) for key in type(self).model_fields}
        return type(self)(**(fields | changes))

    def __eq__(self, other):
        return type(self) is type(other) and identity(
            IProcessHandle, self
        ) == identity(IProcessHandle, other)

    def __hash__(self):
        return hash(identity(IProcessHandle, self))
