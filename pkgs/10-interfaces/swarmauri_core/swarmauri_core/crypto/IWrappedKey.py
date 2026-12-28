"""Carry a wrapped key and its wrapping metadata."""

from abc import ABC, abstractmethod
from typing import Self


class IWrappedKey(ABC):
    """Carry a wrapped key and its wrapping metadata."""

    kek_kid: str
    kek_version: int
    wrap_alg: str
    wrapped: bytes
    nonce: bytes | None
    tag: bytes | None

    @abstractmethod
    def to_payload(self) -> dict[str, object]:
        """Return domain fields without component metadata."""

    @abstractmethod
    def revised(self, **changes: object) -> Self:
        """Return a validated copy with the supplied changes."""
