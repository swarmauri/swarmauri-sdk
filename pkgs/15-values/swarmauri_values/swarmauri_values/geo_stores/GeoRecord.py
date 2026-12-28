"""Associate an identifier with a WGS84 point."""

from typing import Self

from pydantic import BaseModel, ConfigDict, Field, model_validator
from swarmauri_core.geo_stores import IGeoRecord

from swarmauri_values._record_fields import bind_fields, identity

from .GeoPoint import GeoPoint


class GeoRecord(IGeoRecord, BaseModel):
    """Associate an identifier with a WGS84 point."""

    model_config = ConfigDict(
        frozen=True, extra="forbid", arbitrary_types_allowed=True
    )
    id: str = Field(...)
    point: GeoPoint

    def __init__(self, *args, **data):
        bind_fields(IGeoRecord, args, data)
        super().__init__(**data)

    def to_payload(self) -> dict[str, object]:
        return {
            "id": self.id,
            "point": self.point.to_payload(),
        }

    def revised(self, **changes: object) -> Self:
        fields = {key: getattr(self, key) for key in type(self).model_fields}
        return type(self)(**(fields | changes))

    def __eq__(self, other):
        return type(self) is type(other) and identity(
            IGeoRecord, self
        ) == identity(IGeoRecord, other)

    def __hash__(self):
        return hash(identity(IGeoRecord, self))

    @model_validator(mode="after")
    def _validate_record(self) -> Self:
        if not self.id:
            raise ValueError("record id must not be empty")
        return self
