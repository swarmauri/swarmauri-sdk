from math import isfinite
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
        from swarmauri_base.measurements.pairwise import central_angle

        distance = self.radius_m * central_angle(
            x.latitude, x.longitude, y.latitude, y.longitude
        )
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
