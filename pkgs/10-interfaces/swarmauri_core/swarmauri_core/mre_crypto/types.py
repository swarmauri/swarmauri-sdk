"""Types for Multi-Recipient Encryption (MRE)."""

from __future__ import annotations

from .IRecipientInfo import IRecipientInfo as IRecipientInfo
from .IMultiRecipientEnvelope import (
    IMultiRecipientEnvelope as IMultiRecipientEnvelope,
)


# Local scalar aliases to avoid circular imports
KeyId = str
KeyVersion = int
Alg = str

RecipientId = str


__all__ = [
    "IRecipientInfo",
    "IMultiRecipientEnvelope",
    "RecipientId",
    "KeyId",
    "KeyVersion",
    "Alg",
]
