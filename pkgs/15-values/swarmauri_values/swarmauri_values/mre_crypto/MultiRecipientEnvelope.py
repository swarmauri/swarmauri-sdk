"""Carry a ciphertext and the corresponding recipient records."""

from typing import Self

from pydantic import BaseModel, ConfigDict
from swarmauri_core.mre_crypto import IMultiRecipientEnvelope

from swarmauri_values._record_fields import bind_fields, identity

from .RecipientInfo import RecipientInfo


class MultiRecipientEnvelope(IMultiRecipientEnvelope, BaseModel):
    """Carry a ciphertext and the corresponding recipient records."""

    model_config = ConfigDict(
        frozen=True, extra="forbid", arbitrary_types_allowed=True
    )
    enc_alg: str
    nonce: bytes
    ct: bytes
    tag: bytes
    recipients: tuple[RecipientInfo, ...]
    aad: bytes | None = None

    def __init__(self, *args, **data):
        bind_fields(IMultiRecipientEnvelope, args, data)
        super().__init__(**data)

    def to_payload(self) -> dict[str, object]:
        return {
            "enc_alg": self.enc_alg,
            "nonce": self.nonce,
            "ct": self.ct,
            "tag": self.tag,
            "recipients": tuple(item.to_payload() for item in self.recipients),
            "aad": self.aad,
        }

    def revised(self, **changes: object) -> Self:
        fields = {key: getattr(self, key) for key in type(self).model_fields}
        return type(self)(**(fields | changes))

    def __eq__(self, other):
        return type(self) is type(other) and identity(
            IMultiRecipientEnvelope, self
        ) == identity(IMultiRecipientEnvelope, other)

    def __hash__(self):
        return hash(identity(IMultiRecipientEnvelope, self))
