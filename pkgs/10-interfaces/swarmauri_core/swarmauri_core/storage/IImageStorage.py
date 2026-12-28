"""Image hosting with provider-assigned identifiers."""

from abc import ABC, abstractmethod
from typing import Protocol


class IImageUpload(Protocol):
    """Public receipt without provider credentials or deletion links."""

    @property
    def url(self) -> str: ...

    @property
    def provider_id(self) -> str: ...

    @property
    def expiration_seconds(self) -> int | None:
        """Requested lifetime in seconds, or None for no requested expiry."""
        ...


class IImageStorage(ABC):
    """Upload images without assuming a caller-managed object namespace."""

    @abstractmethod
    def upload(
        self,
        image: bytes,
        *,
        name: str | None = None,
        expiration: int | None = None,
    ) -> IImageUpload:
        """Host encoded image bytes with an optional name and lifetime in seconds."""
        pass
