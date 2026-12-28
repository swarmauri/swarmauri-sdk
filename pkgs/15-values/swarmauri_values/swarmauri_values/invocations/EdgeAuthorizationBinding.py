"""Configure an edge's caller, target and permission ceiling."""

from typing import Self

from pydantic import BaseModel, ConfigDict
from swarmauri_core.invocations import IEdgeAuthorizationBinding

from swarmauri_values._record_fields import bind_fields, identity
from swarmauri_values.permissions import Permission


class EdgeAuthorizationBinding(IEdgeAuthorizationBinding, BaseModel):
    """Configure an edge's caller, target and permission ceiling."""

    model_config = ConfigDict(
        frozen=True, extra="forbid", arbitrary_types_allowed=True
    )
    edge_id: str
    caller: str
    service: str
    operation: str
    permissions: tuple[Permission, ...]
    delegated: bool = True

    def __init__(self, *args, **data):
        bind_fields(IEdgeAuthorizationBinding, args, data)
        super().__init__(**data)

    def to_payload(self) -> dict[str, object]:
        return {
            "edge_id": self.edge_id,
            "caller": self.caller,
            "service": self.service,
            "operation": self.operation,
            "permissions": tuple(
                item.to_payload() for item in self.permissions
            ),
            "delegated": self.delegated,
        }

    def revised(self, **changes: object) -> Self:
        fields = {key: getattr(self, key) for key in type(self).model_fields}
        return type(self)(**(fields | changes))

    def __eq__(self, other):
        return type(self) is type(other) and identity(
            IEdgeAuthorizationBinding, self
        ) == identity(IEdgeAuthorizationBinding, other)

    def __hash__(self):
        return hash(identity(IEdgeAuthorizationBinding, self))
