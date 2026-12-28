"""Carry a wrapped key and its recipient identifier."""

from abc import ABC, abstractmethod
from typing import Self


class IRecipientInfo(ABC):
    """Carry a wrapped key and its recipient identifier."""

    kid: str
    version: int
    wrap_alg: str
    wrapped_key: bytes
    nonce: bytes | None

    @abstractmethod
    def to_payload(self) -> dict[str, object]:
        """Return domain fields without component metadata."""

    @abstractmethod
    def revised(self, **changes: object) -> Self:
        """Return a validated copy with the supplied changes."""
