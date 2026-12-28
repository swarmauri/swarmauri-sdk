"""Describe a single key version."""

from typing import Literal, Self
from swarmauri_base.crypto.enums import KeyState
from pydantic import ConfigDict, Field
from swarmauri_core.crypto import IKeyVersionInfo
from swarmauri_base.ComponentBase import ComponentBase, ResourceTypes
from swarmauri_base._record_fields import bind_fields, identity


@ComponentBase.register_model()
class KeyVersionInfoBase(IKeyVersionInfo, ComponentBase):
    """Describe a single key version."""

    model_config = ConfigDict(
        frozen=True, extra="forbid", arbitrary_types_allowed=True
    )
    type: Literal["KeyVersionInfoBase"] = "KeyVersionInfoBase"
    resource: Literal["KeyVersionInfo"] = ResourceTypes.KEY_VERSION_INFO.value
    version: int = Field(...)
    created_at: float
    state: KeyState
    thumbprint: str | None = None

    def __init__(self, *args, **data):
        bind_fields(IKeyVersionInfo, args, data)
        super().__init__(**data)

    def to_payload(self) -> dict[str, object]:
        return {
            "version": self.version,
            "created_at": self.created_at,
            "state": self.state,
            "thumbprint": self.thumbprint,
        }

    def revised(self, **changes: object) -> Self:
        fields = {key: getattr(self, key) for key in type(self).model_fields}
        return type(self)(**(fields | changes))

    def __eq__(self, other):
        return type(self) is type(other) and identity(
            IKeyVersionInfo, self
        ) == identity(IKeyVersionInfo, other)

    def __hash__(self):
        return hash(identity(IKeyVersionInfo, self))
