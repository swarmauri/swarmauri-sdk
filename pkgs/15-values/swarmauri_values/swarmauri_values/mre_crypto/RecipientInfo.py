"""Carry a wrapped key and its recipient identifier."""

from typing import Self

from pydantic import BaseModel, ConfigDict, Field
from swarmauri_core.mre_crypto import IRecipientInfo

from swarmauri_values._record_fields import bind_fields, identity


class RecipientInfo(IRecipientInfo, BaseModel):
    """Carry a wrapped key and its recipient identifier."""

    model_config = ConfigDict(
        frozen=True, extra="forbid", arbitrary_types_allowed=True
    )
    kid: str
    version: int = Field(...)
    wrap_alg: str
    wrapped_key: bytes
    nonce: bytes | None = None

    def __init__(self, *args, **data):
        bind_fields(IRecipientInfo, args, data)
        super().__init__(**data)

    def to_payload(self) -> dict[str, object]:
        return {
            "kid": self.kid,
            "version": self.version,
            "wrap_alg": self.wrap_alg,
            "wrapped_key": self.wrapped_key,
            "nonce": self.nonce,
        }

    def revised(self, **changes: object) -> Self:
        fields = {key: getattr(self, key) for key in type(self).model_fields}
        return type(self)(**(fields | changes))

    def __eq__(self, other):
        return type(self) is type(other) and identity(
            IRecipientInfo, self
        ) == identity(IRecipientInfo, other)

    def __hash__(self):
        return hash(identity(IRecipientInfo, self))
