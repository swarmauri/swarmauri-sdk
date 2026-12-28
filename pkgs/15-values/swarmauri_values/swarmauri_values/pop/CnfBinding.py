"""Confirmation binding requirement expressed by the access token."""

from typing import Self

from pydantic import BaseModel, ConfigDict
from swarmauri_core.pop import ICnfBinding

from swarmauri_values._record_fields import bind_fields, identity
from swarmauri_values.pop.enums import BindType


class CnfBinding(ICnfBinding, BaseModel):
    """Confirmation binding requirement expressed by the access token."""

    model_config = ConfigDict(
        frozen=True, extra="forbid", arbitrary_types_allowed=True
    )
    bind_type: BindType
    value_b64u: str

    def __init__(self, *args, **data):
        bind_fields(ICnfBinding, args, data)
        super().__init__(**data)

    def to_payload(self) -> dict[str, object]:
        return {
            "bind_type": self.bind_type,
            "value_b64u": self.value_b64u,
        }

    def revised(self, **changes: object) -> Self:
        fields = {key: getattr(self, key) for key in type(self).model_fields}
        return type(self)(**(fields | changes))

    def __eq__(self, other):
        return type(self) is type(other) and identity(
            ICnfBinding, self
        ) == identity(ICnfBinding, other)

    def __hash__(self):
        return hash(identity(ICnfBinding, self))
