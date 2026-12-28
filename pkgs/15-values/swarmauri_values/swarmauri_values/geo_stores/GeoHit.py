"""Report a matching record and its distance in metres."""

from typing import Self

from pydantic import BaseModel, ConfigDict
from swarmauri_core.geo_stores import IGeoHit

from swarmauri_values._record_fields import bind_fields, identity

from .GeoRecord import GeoRecord


class GeoHit(IGeoHit, BaseModel):
    """Report a matching record and its distance in metres."""

    model_config = ConfigDict(
        frozen=True, extra="forbid", arbitrary_types_allowed=True
    )
    record: GeoRecord
    distance_m: float

    def __init__(self, *args, **data):
        bind_fields(IGeoHit, args, data)
        super().__init__(**data)

    def to_payload(self) -> dict[str, object]:
        return {
            "record": self.record.to_payload(),
            "distance_m": self.distance_m,
        }

    def revised(self, **changes: object) -> Self:
        fields = {key: getattr(self, key) for key in type(self).model_fields}
        return type(self)(**(fields | changes))

    def __eq__(self, other):
        return type(self) is type(other) and identity(
            IGeoHit, self
        ) == identity(IGeoHit, other)

    def __hash__(self):
        return hash(identity(IGeoHit, self))
