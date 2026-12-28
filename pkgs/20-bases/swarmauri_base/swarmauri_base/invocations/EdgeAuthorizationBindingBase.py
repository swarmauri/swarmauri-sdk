"""Configure an edge's caller, target and permission ceiling."""

from typing import Literal, Self
from pydantic import ConfigDict
from swarmauri_core.invocations import IEdgeAuthorizationBinding
from swarmauri_core.permissions import IPermission
from swarmauri_base.ComponentBase import ComponentBase, ResourceTypes
from swarmauri_base._record_fields import bind_fields, identity


@ComponentBase.register_model()
class EdgeAuthorizationBindingBase(IEdgeAuthorizationBinding, ComponentBase):
    """Configure an edge's caller, target and permission ceiling."""

    model_config = ConfigDict(
        frozen=True, extra="forbid", arbitrary_types_allowed=True
    )
    type: Literal["EdgeAuthorizationBindingBase"] = (
        "EdgeAuthorizationBindingBase"
    )
    resource: Literal["EdgeAuthorizationBinding"] = (
        ResourceTypes.EDGE_AUTHORIZATION_BINDING.value
    )
    edge_id: str
    caller: str
    service: str
    operation: str
    permissions: tuple[IPermission, ...]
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
