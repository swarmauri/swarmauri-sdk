"""Contract for Grant values."""

from typing import Self
from abc import ABC, abstractmethod
from swarmauri_core.permissions import IPermission


class IGrant(ABC):
    """Authorize a holder within a task and optional parent grant."""

    grant_id: str
    task_id: str
    subject: str
    holder: str
    tenant: str
    permissions: tuple[IPermission, ...]
    expires_at: int
    remaining_depth: int
    parent_id: str | None
    revoked: bool
    revision: int

    @abstractmethod
    def to_payload(self) -> dict[str, object]:
        """Return domain fields without component metadata."""

    @abstractmethod
    def revised(self, **changes: object) -> Self:
        """Validate a replacement while keeping the original unchanged."""
