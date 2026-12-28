"""Associate an identifier with a WGS84 point."""

from typing import Literal, Self
from pydantic import ConfigDict, Field, model_validator
from swarmauri_core.geo_stores import IGeoRecord, IGeoPoint
from swarmauri_base.ComponentBase import ComponentBase, ResourceTypes
from swarmauri_base._record_fields import bind_fields, identity


@ComponentBase.register_model()
class GeoRecordBase(IGeoRecord, ComponentBase):
    """Associate an identifier with a WGS84 point."""

    model_config = ConfigDict(
        frozen=True, extra="forbid", arbitrary_types_allowed=True
    )
    type: Literal["GeoRecordBase"] = "GeoRecordBase"
    resource: Literal["GeoRecord"] = ResourceTypes.GEO_RECORD.value
    id: str = Field(...)
    point: IGeoPoint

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
