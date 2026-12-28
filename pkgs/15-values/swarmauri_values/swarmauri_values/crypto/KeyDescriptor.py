"""Describe a key and its version history."""

from typing import Self
from swarmauri_values.crypto.enums import (
    ExportPolicy,
    KeyType,
    KeyState,
    KeyUse,
)
from pydantic import ConfigDict, Field
from swarmauri_core.crypto import IKeyDescriptor
from .KeyVersionInfo import KeyVersionInfo
from pydantic import BaseModel
from swarmauri_values._record_fields import bind_fields, identity


class KeyDescriptor(IKeyDescriptor, BaseModel):
    """Describe a key and its version history."""

    model_config = ConfigDict(
        frozen=True, extra="forbid", arbitrary_types_allowed=True
    )
    kid: str
    name: str | None = Field(...)
    key_type: KeyType
    state: KeyState
    primary_version: int
    uses: tuple[KeyUse, ...]
    export_policy: ExportPolicy
    tags: dict[str, str]
    versions: tuple[KeyVersionInfo, ...]

    def __init__(self, *args, **data):
        if "type" in data:
            if "key_type" in data:
                raise TypeError("Duplicate key type")
            data["key_type"] = data.pop("type")
        bind_fields(IKeyDescriptor, args, data)
        super().__init__(**data)

    def to_payload(self) -> dict[str, object]:
        return {
            "kid": self.kid,
            "name": self.name,
            "type": self.key_type,
            "state": self.state,
            "primary_version": self.primary_version,
            "uses": self.uses,
            "export_policy": self.export_policy,
            "tags": self.tags,
            "versions": tuple(item.to_payload() for item in self.versions),
        }

    def revised(self, **changes: object) -> Self:
        fields = {key: getattr(self, key) for key in type(self).model_fields}
        return type(self)(**(fields | changes))

    def __eq__(self, other):
        return type(self) is type(other) and identity(
            IKeyDescriptor, self
        ) == identity(IKeyDescriptor, other)

    def __hash__(self):
        return hash(identity(IKeyDescriptor, self))
