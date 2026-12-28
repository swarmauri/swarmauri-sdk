"""Describe a graph independently of scheduling or transport."""

from typing import Literal, Self
from pydantic import ConfigDict, Field, model_validator
from swarmauri_core.workflows import (
    IGraphDefinition,
    INodeDefinition,
    IEdgeDefinition,
)
from swarmauri_base.ComponentBase import ComponentBase, ResourceTypes
from swarmauri_base._record_fields import bind_fields, identity


@ComponentBase.register_model()
class GraphDefinitionBase(IGraphDefinition, ComponentBase):
    """Describe a graph independently of scheduling or transport."""

    model_config = ConfigDict(
        frozen=True, extra="forbid", arbitrary_types_allowed=True
    )
    type: Literal["GraphDefinitionBase"] = "GraphDefinitionBase"
    resource: Literal["GraphDefinition"] = ResourceTypes.GRAPH_DEFINITION.value
    graph_id: str
    version: str = Field(...)
    nodes: tuple[INodeDefinition, ...]
    edges: tuple[IEdgeDefinition, ...]

    def __init__(self, *args, **data):
        bind_fields(IGraphDefinition, args, data)
        super().__init__(**data)

    def to_payload(self) -> dict[str, object]:
        return {
            "graph_id": self.graph_id,
            "version": self.version,
            "nodes": tuple(item.to_payload() for item in self.nodes),
            "edges": tuple(item.to_payload() for item in self.edges),
        }

    def revised(self, **changes: object) -> Self:
        fields = {key: getattr(self, key) for key in type(self).model_fields}
        return type(self)(**(fields | changes))

    def __eq__(self, other):
        return type(self) is type(other) and identity(
            IGraphDefinition, self
        ) == identity(IGraphDefinition, other)

    def __hash__(self):
        return hash(identity(IGraphDefinition, self))

    @model_validator(mode="after")
    def _validate_record(self) -> Self:
        ids = [n.node_id for n in self.nodes]
        edge_ids = [e.edge_id for e in self.edges]
        if len(ids) != len(set(ids)) or len(edge_ids) != len(set(edge_ids)):
            raise ValueError("Graph identifiers must be unique")
        if any(e.source not in ids or e.target not in ids for e in self.edges):
            raise ValueError("Edge references an unknown node")
        return self

    def edge(self, edge_id: str) -> IEdgeDefinition:
        for edge in self.edges:
            if edge.edge_id == edge_id:
                return edge
        raise KeyError(edge_id)
