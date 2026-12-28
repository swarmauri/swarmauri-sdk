"""Associate an identifier with a WGS84 point."""

from typing import Literal
from swarmauri_base.ComponentBase import ComponentBase
from swarmauri_base.geo_stores import GeoRecordBase
from .GeoPoint import GeoPoint


@ComponentBase.register_type(GeoRecordBase, "GeoRecord")
class GeoRecord(GeoRecordBase):
    """Associate an identifier with a WGS84 point."""

    type: Literal["GeoRecord"] = "GeoRecord"
    point: GeoPoint
