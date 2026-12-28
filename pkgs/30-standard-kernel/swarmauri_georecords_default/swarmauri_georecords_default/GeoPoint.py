"""Canonical WGS84 latitude and longitude in degrees, without altitude."""

from typing import Literal
from swarmauri_base.ComponentBase import ComponentBase
from swarmauri_base.geo_stores import GeoPointBase


@ComponentBase.register_type(GeoPointBase, "GeoPoint")
class GeoPoint(GeoPointBase):
    """Canonical WGS84 latitude and longitude in degrees, without altitude."""

    type: Literal["GeoPoint"] = "GeoPoint"
