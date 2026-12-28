"""Bind a graph-local node to a service-registry name."""

from abc import ABC, abstractmethod
from typing import Self, Any


class INodeDefinition(ABC):
    """Bind a graph-local node to a service-registry name."""

    node_id: str
    service: str

    @abstractmethod
    def to_payload(self) -> dict[str, object]:
        """Return only the domain fields without component metadata."""

    @abstractmethod
    def revised(self, **changes: object) -> Self:
        """Return a validated copy with the requested changes."""
