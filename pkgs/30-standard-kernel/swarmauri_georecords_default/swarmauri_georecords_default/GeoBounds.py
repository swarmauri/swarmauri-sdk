"""Inclusive bounds. West greater than east crosses the antimeridian."""

from typing import Literal
from swarmauri_base.ComponentBase import ComponentBase
from swarmauri_base.geo_stores import GeoBoundsBase


@ComponentBase.register_type(GeoBoundsBase, "GeoBounds")
class GeoBounds(GeoBoundsBase):
    """Inclusive bounds. West greater than east crosses the antimeridian."""

    type: Literal["GeoBounds"] = "GeoBounds"
