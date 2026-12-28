"""Canonical WGS84 latitude and longitude in degrees, without altitude."""

from math import isfinite
from typing import Literal, Self
from pydantic import ConfigDict, model_validator
from swarmauri_core.geo_stores import IGeoPoint
from swarmauri_base.ComponentBase import ComponentBase, ResourceTypes
from swarmauri_base._record_fields import bind_fields, identity


@ComponentBase.register_model()
class GeoPointBase(IGeoPoint, ComponentBase):
    """Canonical WGS84 latitude and longitude in degrees, without altitude."""

    model_config = ConfigDict(
        frozen=True, extra="forbid", arbitrary_types_allowed=True
    )
    type: Literal["GeoPointBase"] = "GeoPointBase"
    resource: Literal["GeoPoint"] = ResourceTypes.GEO_POINT.value
    latitude: float
    longitude: float

    def __init__(self, *args, **data):
        bind_fields(IGeoPoint, args, data)
        super().__init__(**data)

    def to_payload(self) -> dict[str, object]:
        return {
            "latitude": self.latitude,
            "longitude": self.longitude,
        }

    def revised(self, **changes: object) -> Self:
        fields = {key: getattr(self, key) for key in type(self).model_fields}
        return type(self)(**(fields | changes))

    def __eq__(self, other):
        return type(self) is type(other) and identity(
            IGeoPoint, self
        ) == identity(IGeoPoint, other)

    def __hash__(self):
        return hash(identity(IGeoPoint, self))

    @model_validator(mode="after")
    def _validate_record(self) -> Self:
        if not isfinite(self.latitude) or not -90 <= self.latitude <= 90:
            raise ValueError("latitude must be finite and within [-90, 90]")
        if not isfinite(self.longitude) or not -180 <= self.longitude <= 180:
            raise ValueError("longitude must be finite and within [-180, 180]")
        if abs(self.latitude) == 90:
            object.__setattr__(self, "longitude", 0.0)
        elif self.longitude == 180:
            object.__setattr__(self, "longitude", -180.0)
        return self
