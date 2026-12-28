"""Normalized HTTP request attributes used for PoP verification."""

from typing import Mapping, Self

from pydantic import BaseModel, ConfigDict
from swarmauri_core.pop import IHttpParts

from swarmauri_values._record_fields import bind_fields, identity


class HttpParts(IHttpParts, BaseModel):
    """Normalized HTTP request attributes used for PoP verification."""

    model_config = ConfigDict(
        frozen=True, extra="forbid", arbitrary_types_allowed=True
    )
    method: str
    url: str
    headers: Mapping[str, str]

    def __init__(self, *args, **data):
        bind_fields(IHttpParts, args, data)
        super().__init__(**data)

    def to_payload(self) -> dict[str, object]:
        return {
            "method": self.method,
            "url": self.url,
            "headers": self.headers,
        }

    def revised(self, **changes: object) -> Self:
        fields = {key: getattr(self, key) for key in type(self).model_fields}
        return type(self)(**(fields | changes))

    def __eq__(self, other):
        return type(self) is type(other) and identity(
            IHttpParts, self
        ) == identity(IHttpParts, other)

    def __hash__(self):
        return hash(identity(IHttpParts, self))
