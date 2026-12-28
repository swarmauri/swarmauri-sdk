"""Carry a ciphertext and the corresponding recipient records."""

from typing import Literal, Self
from pydantic import ConfigDict
from swarmauri_core.mre_crypto import IMultiRecipientEnvelope, IRecipientInfo
from swarmauri_base.ComponentBase import ComponentBase, ResourceTypes
from swarmauri_base._record_fields import bind_fields, identity


@ComponentBase.register_model()
class MultiRecipientEnvelopeBase(IMultiRecipientEnvelope, ComponentBase):
    """Carry a ciphertext and the corresponding recipient records."""

    model_config = ConfigDict(
        frozen=True, extra="forbid", arbitrary_types_allowed=True
    )
    type: Literal["MultiRecipientEnvelopeBase"] = "MultiRecipientEnvelopeBase"
    resource: Literal["MultiRecipientEnvelope"] = (
        ResourceTypes.MULTI_RECIPIENT_ENVELOPE.value
    )
    enc_alg: str
    nonce: bytes
    ct: bytes
    tag: bytes
    recipients: tuple[IRecipientInfo, ...]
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
