"""Carry a ciphertext and the corresponding recipient records."""

from typing import Literal
from swarmauri_base.ComponentBase import ComponentBase
from swarmauri_base.mre_crypto import MultiRecipientEnvelopeBase
from .RecipientInfo import RecipientInfo


@ComponentBase.register_type(
    MultiRecipientEnvelopeBase, "MultiRecipientEnvelope"
)
class MultiRecipientEnvelope(MultiRecipientEnvelopeBase):
    """Carry a ciphertext and the corresponding recipient records."""

    type: Literal["MultiRecipientEnvelope"] = "MultiRecipientEnvelope"
    recipients: tuple[RecipientInfo, ...]
