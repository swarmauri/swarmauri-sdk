from typing import Any, Literal, Sequence

from pydantic import SerializeAsAny
from swarmauri_base.ComponentBase import ComponentBase
from swarmauri_base.metrics.MetricBase import MetricBase
from swarmauri_base.metrics.MetricChecksMixin import MetricChecksMixin


@ComponentBase.register_type(MetricBase, "HausdorffMetric")
class HausdorffMetric(MetricChecksMixin, MetricBase):
    """Hausdorff distance on nonempty finite point sets."""

    type: Literal["HausdorffMetric"] = "HausdorffMetric"
    ground: SerializeAsAny[MetricBase]

    def _same_point(self, x: Sequence[Any], y: Sequence[Any]) -> bool:
        return all(point in y for point in x) and all(
            point in x for point in y
        )

    def distance(self, x: Sequence[Any], y: Sequence[Any]) -> float:
        if not len(x) or not len(y):
            raise ValueError(
                "Hausdorff distance requires two nonempty point sets"
            )
        nearest_left = [float("inf")] * len(x)
        nearest_right = [float("inf")] * len(y)
        for i, left in enumerate(x):
            for j, right in enumerate(y):
                distance = self.ground.distance(left, right)
                nearest_left[i] = min(nearest_left[i], distance)
                nearest_right[j] = min(nearest_right[j], distance)
        return max(max(nearest_left), max(nearest_right))
