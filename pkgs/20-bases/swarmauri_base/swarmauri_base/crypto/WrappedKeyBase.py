"""Carry a wrapped key and its wrapping metadata."""

from typing import Literal, Self
from pydantic import ConfigDict
from swarmauri_core.crypto import IWrappedKey
from swarmauri_base.ComponentBase import ComponentBase, ResourceTypes
from swarmauri_base._record_fields import bind_fields, identity


@ComponentBase.register_model()
class WrappedKeyBase(IWrappedKey, ComponentBase):
    """Carry a wrapped key and its wrapping metadata."""

    model_config = ConfigDict(
        frozen=True, extra="forbid", arbitrary_types_allowed=True
    )
    type: Literal["WrappedKeyBase"] = "WrappedKeyBase"
    resource: Literal["WrappedKey"] = ResourceTypes.WRAPPED_KEY.value
    kek_kid: str
    kek_version: int
    wrap_alg: str
    wrapped: bytes
    nonce: bytes | None = None
    tag: bytes | None = None

    def __init__(self, *args, **data):
        bind_fields(IWrappedKey, args, data)
        super().__init__(**data)

    def to_payload(self) -> dict[str, object]:
        return {
            "kek_kid": self.kek_kid,
            "kek_version": self.kek_version,
            "wrap_alg": self.wrap_alg,
            "wrapped": self.wrapped,
            "nonce": self.nonce,
            "tag": self.tag,
        }

    def revised(self, **changes: object) -> Self:
        fields = {key: getattr(self, key) for key in type(self).model_fields}
        return type(self)(**(fields | changes))

    def __eq__(self, other):
        return type(self) is type(other) and identity(
            IWrappedKey, self
        ) == identity(IWrappedKey, other)

    def __hash__(self):
        return hash(identity(IWrappedKey, self))
