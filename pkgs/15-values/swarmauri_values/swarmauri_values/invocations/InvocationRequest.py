"""Describe one attempt; invocation_id is the idempotency key."""

from typing import Any, Self

from pydantic import BaseModel, ConfigDict, Field
from swarmauri_core.invocations import IInvocationRequest

from swarmauri_values._record_fields import (
    bind_fields,
    identity,
    payload_value,
)
from swarmauri_values.permissions import Permission


class InvocationRequest(IInvocationRequest, BaseModel):
    """Describe one attempt; invocation_id is the idempotency key."""

    model_config = ConfigDict(
        frozen=True, extra="forbid", arbitrary_types_allowed=True
    )
    invocation_id: str
    edge_id: str
    task_id: str
    operation: str
    permission: Permission
    arguments: dict[str, Any] = Field(default_factory=dict)
    parent_execution_id: str | None = None

    def __init__(self, *args, **data):
        bind_fields(IInvocationRequest, args, data)
        super().__init__(**data)

    def to_payload(self) -> dict[str, object]:
        return {
            "invocation_id": self.invocation_id,
            "edge_id": self.edge_id,
            "task_id": self.task_id,
            "operation": self.operation,
            "permission": self.permission.to_payload(),
            "arguments": payload_value(self.arguments),
            "parent_execution_id": self.parent_execution_id,
        }

    def revised(self, **changes: object) -> Self:
        fields = {key: getattr(self, key) for key in type(self).model_fields}
        return type(self)(**(fields | changes))

    def __eq__(self, other):
        return type(self) is type(other) and identity(
            IInvocationRequest, self
        ) == identity(IInvocationRequest, other)

    def __hash__(self):
        return hash(identity(IInvocationRequest, self))
