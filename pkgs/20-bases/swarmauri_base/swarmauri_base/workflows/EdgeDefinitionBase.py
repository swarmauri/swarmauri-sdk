"""Connect graph nodes without granting authority."""

from typing import Literal, Self
from pydantic import ConfigDict
from swarmauri_core.workflows import IEdgeDefinition
from swarmauri_base.ComponentBase import ComponentBase, ResourceTypes
from swarmauri_base._record_fields import bind_fields, identity


@ComponentBase.register_model()
class EdgeDefinitionBase(IEdgeDefinition, ComponentBase):
    """Connect graph nodes without granting authority."""

    model_config = ConfigDict(
        frozen=True, extra="forbid", arbitrary_types_allowed=True
    )
    type: Literal["EdgeDefinitionBase"] = "EdgeDefinitionBase"
    resource: Literal["EdgeDefinition"] = ResourceTypes.EDGE_DEFINITION.value
    edge_id: str
    source: str
    target: str

    def __init__(self, *args, **data):
        bind_fields(IEdgeDefinition, args, data)
        super().__init__(**data)

    def to_payload(self) -> dict[str, object]:
        return {
            "edge_id": self.edge_id,
            "source": self.source,
            "target": self.target,
        }

    def revised(self, **changes: object) -> Self:
        fields = {key: getattr(self, key) for key in type(self).model_fields}
        return type(self)(**(fields | changes))

    def __eq__(self, other):
        return type(self) is type(other) and identity(
            IEdgeDefinition, self
        ) == identity(IEdgeDefinition, other)

    def __hash__(self):
        return hash(identity(IEdgeDefinition, self))
