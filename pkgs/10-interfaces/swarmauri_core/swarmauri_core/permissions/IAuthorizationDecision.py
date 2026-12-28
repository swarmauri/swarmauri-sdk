"""Contract for AuthorizationDecision values."""

from abc import ABC, abstractmethod


class IAuthorizationDecision(ABC):
    """Return a decision without silently granting missing permissions."""

    allowed: bool
    reason: str

    @abstractmethod
    def to_payload(self) -> dict[str, object]:
        """Return domain fields without component metadata."""
