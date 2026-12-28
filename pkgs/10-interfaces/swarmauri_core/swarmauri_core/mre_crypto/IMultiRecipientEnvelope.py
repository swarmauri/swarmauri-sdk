"""Carry a ciphertext and the corresponding recipient records."""

from abc import ABC, abstractmethod
from typing import Self
from .IRecipientInfo import IRecipientInfo


class IMultiRecipientEnvelope(ABC):
    """Carry a ciphertext and the corresponding recipient records."""

    enc_alg: str
    nonce: bytes
    ct: bytes
    tag: bytes
    recipients: tuple[IRecipientInfo, ...]
    aad: bytes | None

    @abstractmethod
    def to_payload(self) -> dict[str, object]:
        """Return domain fields without component metadata."""

    @abstractmethod
    def revised(self, **changes: object) -> Self:
        """Return a validated copy with the supplied changes."""
