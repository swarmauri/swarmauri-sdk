"""Describe one attempt; invocation_id is the idempotency key."""

from abc import ABC, abstractmethod
from typing import Self, Any
from swarmauri_core.permissions import IPermission


class IInvocationRequest(ABC):
    """Describe one attempt; invocation_id is the idempotency key."""

    invocation_id: str
    edge_id: str
    task_id: str
    operation: str
    permission: IPermission
    arguments: dict[str, Any]
    parent_execution_id: str | None

    @abstractmethod
    def to_payload(self) -> dict[str, object]:
        """Return only the domain fields without component metadata."""

    @abstractmethod
    def revised(self, **changes: object) -> Self:
        """Return a validated copy with the requested changes."""
