from typing import Literal
from swarmauri_base.ComponentBase import ComponentBase
from swarmauri_base.metrics.MetricBase import MetricBase
from swarmauri_base.measurements.pairwise import PairwiseOperations, canberra


@ComponentBase.register_type(MetricBase, "CanberraMetric")
class CanberraMetric(PairwiseOperations, MetricBase):
    """Canberra metric on equal-length finite real vectors."""

    type: Literal["CanberraMetric"] = "CanberraMetric"

    def distance(self, x, y) -> float:
        return canberra(x, y)

    def check_triangle_inequality(self, x, y, z):
        return self.distance(x, z) <= self.distance(x, y) + self.distance(y, z)
