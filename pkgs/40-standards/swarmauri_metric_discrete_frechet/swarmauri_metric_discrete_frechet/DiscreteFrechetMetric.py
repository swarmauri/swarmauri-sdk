from itertools import groupby
from typing import Any, Literal, Sequence

from pydantic import SerializeAsAny
from swarmauri_base.ComponentBase import ComponentBase
from swarmauri_base.metrics.MetricBase import MetricBase
from swarmauri_base.metrics.MetricChecksMixin import MetricChecksMixin


@ComponentBase.register_type(MetricBase, "DiscreteFrechetMetric")
class DiscreteFrechetMetric(MetricChecksMixin, MetricBase):
    """Discrete Fréchet distance on nonempty traces modulo stuttering."""

    type: Literal["DiscreteFrechetMetric"] = "DiscreteFrechetMetric"
    ground: SerializeAsAny[MetricBase]

    def _same_point(self, x: Sequence[Any], y: Sequence[Any]) -> bool:
        return [point for point, _ in groupby(x)] == [
            point for point, _ in groupby(y)
        ]

    def distance(self, x: Sequence[Any], y: Sequence[Any]) -> float:
        if not len(x) or not len(y):
            raise ValueError(
                "discrete Fréchet distance requires two nonempty traces"
            )
        if len(y) > len(x):
            x, y = y, x
        # A virtual zero-cost predecessor exists only at the initial pair.
        previous = [0.0, *([float("inf")] * len(y))]
        for left in x:
            current = [float("inf")]
            for j, right in enumerate(y, start=1):
                predecessor = min(current[-1], previous[j], previous[j - 1])
                current.append(
                    max(predecessor, self.ground.distance(left, right))
                )
            previous = current
        return previous[-1]
