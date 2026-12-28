"""Contract for TaskRecord values."""

from typing import Self
from abc import ABC, abstractmethod
from swarmauri_core.permissions import IPermission


class ITaskRecord(ABC):
    """Persist the admitted authority and lifecycle intent for one task."""

    task_id: str
    subject: str
    tenant: str
    permissions: tuple[IPermission, ...]
    expires_at: int
    status: str
    revision: int
    execution_ids: tuple[str, ...]

    @abstractmethod
    def to_payload(self) -> dict[str, object]:
        """Return domain fields without component metadata."""

    @abstractmethod
    def revised(self, **changes: object) -> Self:
        """Validate a replacement while keeping the original unchanged."""
