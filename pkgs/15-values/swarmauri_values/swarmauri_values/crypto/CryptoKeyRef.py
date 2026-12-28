"""Identify a key version with optional public or software key data."""

import hashlib
from typing import Self
from swarmauri_values.crypto.enums import ExportPolicy, KeyType, KeyUse
from pydantic import ConfigDict, Field, model_validator
from swarmauri_core.crypto import ICryptoKeyRef
from pydantic import BaseModel
from swarmauri_values._record_fields import bind_fields, identity


class CryptoKeyRef(ICryptoKeyRef, BaseModel):
    """Identify a key version with optional public or software key data."""

    model_config = ConfigDict(
        frozen=True, extra="forbid", arbitrary_types_allowed=True
    )
    kid: str
    version: int = Field(...)
    key_type: KeyType
    uses: tuple[KeyUse, ...]
    export_policy: ExportPolicy
    uri: str | None = None
    material: bytes | str | None = Field(default=None, repr=False)
    public: bytes | str | None = None
    tags: dict[str, object] | None = None
    fingerprint: str | None = None

    def __init__(self, *args, **data):
        if "type" in data:
            if "key_type" in data:
                raise TypeError("Duplicate key type")
            data["key_type"] = data.pop("type")
        bind_fields(ICryptoKeyRef, args, data)
        if data.get("key_type") == "OPAQUE":
            data["key_type"] = KeyType.OPAQUE
        super().__init__(**data)

    def to_payload(self) -> dict[str, object]:
        return {
            "kid": self.kid,
            "version": self.version,
            "type": self.key_type,
            "uses": self.uses,
            "export_policy": self.export_policy,
            "uri": self.uri,
            "material": self.material,
            "public": self.public,
            "tags": self.tags,
            "fingerprint": self.fingerprint,
        }

    def public_payload(self) -> dict[str, object]:
        """Expose key identity without key material, private tags or URI."""
        return {
            "kid": self.kid,
            "version": self.version,
            "type": self.key_type,
            "uses": self.uses,
            "export_policy": self.export_policy,
            "public": self.public,
        }

    def revised(self, **changes: object) -> Self:
        fields = {key: getattr(self, key) for key in type(self).model_fields}
        return type(self)(**(fields | changes))

    def __eq__(self, other):
        return type(self) is type(other) and identity(
            ICryptoKeyRef, self
        ) == identity(ICryptoKeyRef, other)

    def __hash__(self):
        return hash(identity(ICryptoKeyRef, self))

    @model_validator(mode="after")
    def _validate_record(self) -> Self:
        if self.fingerprint is None:
            data = self.public or self.material or self.kid.encode("utf-8")
            if isinstance(data, str):
                data = data.encode("utf-8")
            object.__setattr__(
                self, "fingerprint", hashlib.sha256(data).hexdigest()
            )
        return self
