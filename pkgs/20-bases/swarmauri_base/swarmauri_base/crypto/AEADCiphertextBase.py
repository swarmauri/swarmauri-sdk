"""Carry authenticated ciphertext and key identity."""

from typing import Literal, Self
from pydantic import ConfigDict, Field
from swarmauri_core.crypto import IAEADCiphertext
from swarmauri_base.ComponentBase import ComponentBase, ResourceTypes
from swarmauri_base._record_fields import bind_fields, identity


@ComponentBase.register_model()
class AEADCiphertextBase(IAEADCiphertext, ComponentBase):
    """Carry authenticated ciphertext and key identity."""

    model_config = ConfigDict(
        frozen=True, extra="forbid", arbitrary_types_allowed=True
    )
    type: Literal["AEADCiphertextBase"] = "AEADCiphertextBase"
    resource: Literal["AEADCiphertext"] = ResourceTypes.AEAD_CIPHERTEXT.value
    kid: str
    version: int = Field(...)
    alg: str
    nonce: bytes
    ct: bytes
    tag: bytes
    aad: bytes | None = None

    def __init__(self, *args, **data):
        bind_fields(IAEADCiphertext, args, data)
        super().__init__(**data)

    def to_payload(self) -> dict[str, object]:
        return {
            "kid": self.kid,
            "version": self.version,
            "alg": self.alg,
            "nonce": self.nonce,
            "ct": self.ct,
            "tag": self.tag,
            "aad": self.aad,
        }

    def revised(self, **changes: object) -> Self:
        fields = {key: getattr(self, key) for key in type(self).model_fields}
        return type(self)(**(fields | changes))

    def __eq__(self, other):
        return type(self) is type(other) and identity(
            IAEADCiphertext, self
        ) == identity(IAEADCiphertext, other)

    def __hash__(self):
        return hash(identity(IAEADCiphertext, self))
