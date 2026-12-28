"""Summarize the current state and permitted uses of a key."""

from typing import Literal, Self
from swarmauri_base.crypto.enums import KeyType, KeyState, KeyUse
from pydantic import ConfigDict, Field
from swarmauri_core.crypto import IKeySummary
from swarmauri_base.ComponentBase import ComponentBase, ResourceTypes
from swarmauri_base._record_fields import bind_fields, identity


@ComponentBase.register_model()
class KeySummaryBase(IKeySummary, ComponentBase):
    """Summarize the current state and permitted uses of a key."""

    model_config = ConfigDict(
        frozen=True, extra="forbid", arbitrary_types_allowed=True
    )
    type: Literal["KeySummaryBase"] = "KeySummaryBase"
    resource: Literal["KeySummary"] = ResourceTypes.KEY_SUMMARY.value
    kid: str
    name: str | None = Field(...)
    key_type: KeyType
    state: KeyState
    primary_version: int
    uses: tuple[KeyUse, ...]
    tags: dict[str, str]

    def __init__(self, *args, **data):
        if "type" in data and data["type"] not in (type(self).__name__,):
            if "key_type" in data:
                raise TypeError("Duplicate key type")
            data["key_type"] = data.pop("type")
        bind_fields(IKeySummary, args, data)
        super().__init__(**data)

    def to_payload(self) -> dict[str, object]:
        return {
            "kid": self.kid,
            "name": self.name,
            "type": self.key_type,
            "state": self.state,
            "primary_version": self.primary_version,
            "uses": self.uses,
            "tags": self.tags,
        }

    def revised(self, **changes: object) -> Self:
        fields = {key: getattr(self, key) for key in type(self).model_fields}
        return type(self)(**(fields | changes))

    def __eq__(self, other):
        return type(self) is type(other) and identity(
            IKeySummary, self
        ) == identity(IKeySummary, other)

    def __hash__(self):
        return hash(identity(IKeySummary, self))
