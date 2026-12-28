"""Describe a single key version."""

from swarmauri_core.crypto.vocabulary import IKeyStateValue
from abc import ABC, abstractmethod
from typing import Self


class IKeyVersionInfo(ABC):
    """Describe a single key version."""

    version: int
    created_at: float
    state: IKeyStateValue
    thumbprint: str | None

    @abstractmethod
    def to_payload(self) -> dict[str, object]:
        """Return domain fields without component metadata."""

    @abstractmethod
    def revised(self, **changes: object) -> Self:
        """Return a validated copy with the supplied changes."""
