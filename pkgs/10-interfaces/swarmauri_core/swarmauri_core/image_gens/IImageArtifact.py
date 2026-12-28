"""Describe a stored image and its generation details."""

from abc import ABC, abstractmethod
from typing import Self


class IImageArtifact(ABC):
    """Describe a stored image and its generation details."""

    artifact_id: str
    media_type: str
    byte_count: int
    provider: str | None
    model: str | None

    @abstractmethod
    def to_payload(self) -> dict[str, object]:
        """Return domain fields without component metadata."""

    @abstractmethod
    def revised(self, **changes: object) -> Self:
        """Return a validated copy with the supplied changes."""
