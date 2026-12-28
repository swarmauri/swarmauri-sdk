"""Image bytes with caller-supplied metadata."""

from abc import ABC, abstractmethod
from typing import Self


class IStoredImage(ABC):
    """Image bytes with caller-supplied metadata."""

    id: str
    data: bytes
    media_type: str
    width: int | None
    height: int | None
    provenance: str | None

    @abstractmethod
    def to_payload(self) -> dict[str, object]:
        """Return domain fields without component metadata."""

    @abstractmethod
    def revised(self, **changes: object) -> Self:
        """Return a validated copy with the supplied changes."""

    @property
    @abstractmethod
    def sha256(self) -> str:
        pass
