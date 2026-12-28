"""Persist scheduling state, lifecycle intent and a driver identity."""

from typing import Literal, Self, Any
from pydantic import ConfigDict, Field, model_validator
from swarmauri_core.executions import IExecutionSnapshot
from swarmauri_base.ComponentBase import ComponentBase, ResourceTypes
from swarmauri_base._record_fields import bind_fields, identity, payload_value


@ComponentBase.register_model()
class ExecutionSnapshotBase(IExecutionSnapshot, ComponentBase):
    """Persist scheduling state, lifecycle intent and a driver identity."""

    model_config = ConfigDict(
        frozen=True, extra="forbid", arbitrary_types_allowed=True
    )
    type: Literal["ExecutionSnapshotBase"] = "ExecutionSnapshotBase"
    resource: Literal["ExecutionSnapshot"] = (
        ResourceTypes.EXECUTION_SNAPSHOT.value
    )
    execution_id: str
    task_id: str
    driver: str
    status: str = "ready"
    state: dict[str, Any] = Field(default_factory=dict)
    result: Any = None
    error: str | None = None
    revision: int = 0
    parent_id: str | None = None

    def __init__(self, *args, **data):
        bind_fields(IExecutionSnapshot, args, data)
        super().__init__(**data)

    def to_payload(self) -> dict[str, object]:
        return {
            "execution_id": self.execution_id,
            "task_id": self.task_id,
            "driver": self.driver,
            "status": self.status,
            "state": payload_value(self.state),
            "result": payload_value(self.result),
            "error": self.error,
            "revision": self.revision,
            "parent_id": self.parent_id,
        }

    def revised(self, **changes: object) -> Self:
        fields = {key: getattr(self, key) for key in type(self).model_fields}
        return type(self)(**(fields | changes))

    def __eq__(self, other):
        return type(self) is type(other) and identity(
            IExecutionSnapshot, self
        ) == identity(IExecutionSnapshot, other)

    def __hash__(self):
        return hash(identity(IExecutionSnapshot, self))

    @model_validator(mode="after")
    def _validate_record(self) -> Self:
        if self.status not in {
            "ready",
            "running",
            "pausing",
            "paused",
            "stopping",
            "stopped",
            "waiting",
            "completed",
            "failed",
        }:
            raise ValueError("Invalid execution status")
        return self
