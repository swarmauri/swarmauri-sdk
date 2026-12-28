"""Report a matching record and its distance in metres."""

from typing import Literal, Self
from pydantic import ConfigDict
from swarmauri_core.geo_stores import IGeoHit, IGeoRecord
from swarmauri_base.ComponentBase import ComponentBase, ResourceTypes
from swarmauri_base._record_fields import bind_fields, identity


@ComponentBase.register_model()
class GeoHitBase(IGeoHit, ComponentBase):
    """Report a matching record and its distance in metres."""

    model_config = ConfigDict(
        frozen=True, extra="forbid", arbitrary_types_allowed=True
    )
    type: Literal["GeoHitBase"] = "GeoHitBase"
    resource: Literal["GeoHit"] = ResourceTypes.GEO_HIT.value
    record: IGeoRecord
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
