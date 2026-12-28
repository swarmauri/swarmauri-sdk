"""Connect graph nodes without granting authority."""

from abc import ABC, abstractmethod
from typing import Self, Any


class IEdgeDefinition(ABC):
    """Connect graph nodes without granting authority."""

    edge_id: str
    source: str
    target: str

    @abstractmethod
    def to_payload(self) -> dict[str, object]:
        """Return only the domain fields without component metadata."""

    @abstractmethod
    def revised(self, **changes: object) -> Self:
        """Return a validated copy with the requested changes."""
