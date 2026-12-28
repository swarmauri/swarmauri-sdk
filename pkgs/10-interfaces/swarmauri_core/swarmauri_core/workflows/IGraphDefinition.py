"""Describe a graph independently of scheduling or transport."""

from abc import ABC, abstractmethod
from typing import Self, Any
from .INodeDefinition import INodeDefinition
from .IEdgeDefinition import IEdgeDefinition


class IGraphDefinition(ABC):
    """Describe a graph independently of scheduling or transport."""

    graph_id: str
    version: str
    nodes: tuple[INodeDefinition, ...]
    edges: tuple[IEdgeDefinition, ...]

    @abstractmethod
    def to_payload(self) -> dict[str, object]:
        """Return only the domain fields without component metadata."""

    @abstractmethod
    def revised(self, **changes: object) -> Self:
        """Return a validated copy with the requested changes."""

    @abstractmethod
    def edge(self, edge_id: str) -> IEdgeDefinition:
        """Look up an edge by its graph-local identifier."""
