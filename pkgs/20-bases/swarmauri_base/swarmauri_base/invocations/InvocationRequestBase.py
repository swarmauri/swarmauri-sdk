"""Describe one attempt; invocation_id is the idempotency key."""

from typing import Literal, Self, Any
from pydantic import ConfigDict, Field
from swarmauri_core.invocations import IInvocationRequest
from swarmauri_core.permissions import IPermission
from swarmauri_base.ComponentBase import ComponentBase, ResourceTypes
from swarmauri_base._record_fields import bind_fields, identity, payload_value


@ComponentBase.register_model()
class InvocationRequestBase(IInvocationRequest, ComponentBase):
    """Describe one attempt; invocation_id is the idempotency key."""

    model_config = ConfigDict(
        frozen=True, extra="forbid", arbitrary_types_allowed=True
    )
    type: Literal["InvocationRequestBase"] = "InvocationRequestBase"
    resource: Literal["InvocationRequest"] = (
        ResourceTypes.INVOCATION_REQUEST.value
    )
    invocation_id: str
    edge_id: str
    task_id: str
    operation: str
    permission: IPermission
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
