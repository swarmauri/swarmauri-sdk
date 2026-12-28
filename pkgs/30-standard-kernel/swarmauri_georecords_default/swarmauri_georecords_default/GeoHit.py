"""Report a matching record and its distance in metres."""

from typing import Literal
from swarmauri_base.ComponentBase import ComponentBase
from swarmauri_base.geo_stores import GeoHitBase
from .GeoRecord import GeoRecord


@ComponentBase.register_type(GeoHitBase, "GeoHit")
class GeoHit(GeoHitBase):
    """Report a matching record and its distance in metres."""

    type: Literal["GeoHit"] = "GeoHit"
    record: GeoRecord
