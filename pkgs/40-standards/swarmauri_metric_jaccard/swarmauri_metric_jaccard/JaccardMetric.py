from typing import Literal
from swarmauri_base.ComponentBase import ComponentBase
from swarmauri_base.metrics.MetricBase import MetricBase
from swarmauri_base.measurements.pairwise import PairwiseOperations, jaccard


@ComponentBase.register_type(MetricBase, "JaccardMetric")
class JaccardMetric(PairwiseOperations, MetricBase):
    """Jaccard metric on finite sets."""

    type: Literal["JaccardMetric"] = "JaccardMetric"

    def distance(self, x, y) -> float:
        return jaccard(x, y)

    def check_triangle_inequality(self, x, y, z):
        return self.distance(x, z) <= self.distance(x, y) + self.distance(y, z)
