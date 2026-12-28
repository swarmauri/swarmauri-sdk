"""Contract for DelegatedCredential values."""

from abc import ABC, abstractmethod
from swarmauri_core.delegation.IGrant import IGrant


class IDelegatedCredential(ABC):
    """Return a credential alongside its server-side authority record."""

    grant: IGrant
    token: str

    @abstractmethod
    def to_payload(self) -> dict[str, object]:
        """Return domain fields without component metadata."""
