"""Bind a graph-local node to a service-registry name."""

from typing import Literal, Self
from pydantic import ConfigDict
from swarmauri_core.workflows import INodeDefinition
from swarmauri_base.ComponentBase import ComponentBase, ResourceTypes
from swarmauri_base._record_fields import bind_fields, identity


@ComponentBase.register_model()
class NodeDefinitionBase(INodeDefinition, ComponentBase):
    """Bind a graph-local node to a service-registry name."""

    model_config = ConfigDict(
        frozen=True, extra="forbid", arbitrary_types_allowed=True
    )
    type: Literal["NodeDefinitionBase"] = "NodeDefinitionBase"
    resource: Literal["NodeDefinition"] = ResourceTypes.NODE_DEFINITION.value
    node_id: str
    service: str

    def __init__(self, *args, **data):
        bind_fields(INodeDefinition, args, data)
        super().__init__(**data)

    def to_payload(self) -> dict[str, object]:
        return {
            "node_id": self.node_id,
            "service": self.service,
        }

    def revised(self, **changes: object) -> Self:
        fields = {key: getattr(self, key) for key in type(self).model_fields}
        return type(self)(**(fields | changes))

    def __eq__(self, other):
        return type(self) is type(other) and identity(
            INodeDefinition, self
        ) == identity(INodeDefinition, other)

    def __hash__(self):
        return hash(identity(INodeDefinition, self))
