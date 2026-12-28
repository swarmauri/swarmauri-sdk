"""Shared scalar aliases and multi-recipient contracts."""

from ..mre_crypto.types import IMultiRecipientEnvelope, IRecipientInfo

KeyId = str
KeyVersion = int
Alg = str
IMultiRecipient = IMultiRecipientEnvelope

__all__ = [
    "KeyId",
    "KeyVersion",
    "Alg",
    "IRecipientInfo",
    "IMultiRecipientEnvelope",
    "IMultiRecipient",
]
