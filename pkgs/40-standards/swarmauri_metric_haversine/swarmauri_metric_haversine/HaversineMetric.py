from math import atan2, cos, isfinite, radians, sin, sqrt
from typing import Literal, Sequence

from pydantic import Field
from swarmauri_base.ComponentBase import ComponentBase
from swarmauri_base.metrics.MetricBase import MetricBase
from swarmauri_core.geo_stores import GeoPoint


@ComponentBase.register_type(MetricBase, "HaversineMetric")
class HaversineMetric(MetricBase):
    """Great-circle distance in metres on a sphere of configurable radius."""

    type: Literal["HaversineMetric"] = "HaversineMetric"
    radius_m: float = Field(
        default=6_371_008.8, gt=0, allow_inf_nan=False, frozen=True
    )

    def distance(self, x: GeoPoint, y: GeoPoint) -> float:
        if x == y:
            return 0.0
        delta_lon = abs(x.longitude - y.longitude)
        if delta_lon > 180:
            delta_lon = 360 - delta_lon
        cos_x = 0.0 if abs(x.latitude) == 90 else cos(radians(x.latitude))
        cos_y = 0.0 if abs(y.latitude) == 90 else cos(radians(y.latitude))
        cosine_product = cos_x * cos_y
        a = sin(radians(x.latitude - y.latitude) / 2) ** 2
        a += cosine_product * sin(radians(delta_lon) / 2) ** 2
        if a <= 0.5:
            complement = 1 - a
        else:
            # The haversine to the antipode equals 1 - a without cancellation.
            complement = sin(radians(x.latitude + y.latitude) / 2) ** 2
            complement += (
                cosine_product * sin(radians(180 - delta_lon) / 2) ** 2
            )
        distance = self.radius_m * (2 * atan2(sqrt(a), sqrt(complement)))
        if not isfinite(distance):
            raise OverflowError(
                "distance exceeds the supported floating-point range"
            )
        return distance

    def distances(
        self,
        x: GeoPoint | Sequence[GeoPoint],
        y: GeoPoint | Sequence[GeoPoint],
    ) -> list[float] | list[list[float]]:
        if isinstance(x, GeoPoint):
            return [
                self.distance(x, point)
                for point in ([y] if isinstance(y, GeoPoint) else y)
            ]
        if isinstance(y, GeoPoint):
            return [self.distance(point, y) for point in x]
        return [[self.distance(point, other) for other in y] for point in x]

    def check_non_negativity(self, x: GeoPoint, y: GeoPoint) -> bool:
        return self.distance(x, y) >= 0

    def check_identity_of_indiscernibles(
        self, x: GeoPoint, y: GeoPoint
    ) -> bool:
        return (self.distance(x, y) == 0) == (x == y)

    def check_symmetry(self, x: GeoPoint, y: GeoPoint) -> bool:
        return self.distance(x, y) == self.distance(y, x)

    def check_triangle_inequality(
        self, x: GeoPoint, y: GeoPoint, z: GeoPoint
    ) -> bool:
        from math import isclose

        direct = self.distance(x, z)
        via = self.distance(x, y) + self.distance(y, z)
        return direct <= via or isclose(direct, via, rel_tol=1e-14)
