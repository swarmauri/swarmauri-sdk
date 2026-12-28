"""Normalized HTTP request attributes used for PoP verification."""

from abc import ABC, abstractmethod
from typing import Mapping, Self


class IHttpParts(ABC):
    """Normalized HTTP request attributes used for PoP verification."""

    method: str
    url: str
    headers: Mapping[str, str]

    @abstractmethod
    def to_payload(self) -> dict[str, object]:
        """Return domain fields without component metadata."""

    @abstractmethod
    def revised(self, **changes: object) -> Self:
        """Return a validated copy with the supplied changes."""
