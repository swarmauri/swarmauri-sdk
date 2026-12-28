"""Inclusive bounds. West greater than east crosses the antimeridian."""

from typing import Literal, Self
from pydantic import ConfigDict, model_validator
from swarmauri_core.geo_stores import IGeoBounds, IGeoPoint
from swarmauri_base.ComponentBase import ComponentBase, ResourceTypes
from swarmauri_base._record_fields import bind_fields, identity


@ComponentBase.register_model()
class GeoBoundsBase(IGeoBounds, ComponentBase):
    """Inclusive bounds. West greater than east crosses the antimeridian."""

    model_config = ConfigDict(
        frozen=True, extra="forbid", arbitrary_types_allowed=True
    )
    type: Literal["GeoBoundsBase"] = "GeoBoundsBase"
    resource: Literal["GeoBounds"] = ResourceTypes.GEO_BOUNDS.value
    south: float
    west: float
    north: float
    east: float

    def __init__(self, *args, **data):
        bind_fields(IGeoBounds, args, data)
        super().__init__(**data)

    def to_payload(self) -> dict[str, object]:
        return {
            "south": self.south,
            "west": self.west,
            "north": self.north,
            "east": self.east,
        }

    def revised(self, **changes: object) -> Self:
        fields = {key: getattr(self, key) for key in type(self).model_fields}
        return type(self)(**(fields | changes))

    def __eq__(self, other):
        return type(self) is type(other) and identity(
            IGeoBounds, self
        ) == identity(IGeoBounds, other)

    def __hash__(self):
        return hash(identity(IGeoBounds, self))

    @model_validator(mode="after")
    def _validate_record(self) -> Self:
        if not -90 <= self.south <= self.north <= 90:
            raise ValueError(
                "latitude bounds must be ordered within [-90, 90]"
            )
        if not (-180 <= self.west <= 180 and -180 <= self.east <= 180):
            raise ValueError("longitude bounds must be within [-180, 180]")
        return self

    def contains(self, point: IGeoPoint) -> bool:
        if not self.south <= point.latitude <= self.north:
            return False
        if abs(point.latitude) == 90:
            return True
        longitudes = (
            (-180, 180) if point.longitude == -180 else (point.longitude,)
        )
        if self.west <= self.east:
            return any((self.west <= lon <= self.east for lon in longitudes))
        return any(
            (lon >= self.west or lon <= self.east for lon in longitudes)
        )
