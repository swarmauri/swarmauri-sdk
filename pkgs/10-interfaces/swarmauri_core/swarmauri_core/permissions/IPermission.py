"""Contract for Permission values."""

from abc import ABC, abstractmethod


class IPermission(ABC):
    """Allow one exact action on one exact resource within a tenant."""

    action: str
    target: str
    tenant: str

    @abstractmethod
    def to_payload(self) -> dict[str, object]:
        """Return domain fields without component metadata."""
