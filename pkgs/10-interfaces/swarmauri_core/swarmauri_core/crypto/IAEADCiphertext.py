"""Carry authenticated ciphertext and key identity."""

from abc import ABC, abstractmethod
from typing import Self


class IAEADCiphertext(ABC):
    """Carry authenticated ciphertext and key identity."""

    kid: str
    version: int
    alg: str
    nonce: bytes
    ct: bytes
    tag: bytes
    aad: bytes | None

    @abstractmethod
    def to_payload(self) -> dict[str, object]:
        """Return domain fields without component metadata."""

    @abstractmethod
    def revised(self, **changes: object) -> Self:
        """Return a validated copy with the supplied changes."""
