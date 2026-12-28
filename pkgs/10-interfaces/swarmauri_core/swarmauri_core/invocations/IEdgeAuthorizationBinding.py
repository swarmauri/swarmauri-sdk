"""Configure an edge's caller, target and permission ceiling."""

from abc import ABC, abstractmethod
from typing import Self, Any
from swarmauri_core.permissions import IPermission


class IEdgeAuthorizationBinding(ABC):
    """Configure an edge's caller, target and permission ceiling."""

    edge_id: str
    caller: str
    service: str
    operation: str
    permissions: tuple[IPermission, ...]
    delegated: bool

    @abstractmethod
    def to_payload(self) -> dict[str, object]:
        """Return only the domain fields without component metadata."""

    @abstractmethod
    def revised(self, **changes: object) -> Self:
        """Return a validated copy with the requested changes."""
