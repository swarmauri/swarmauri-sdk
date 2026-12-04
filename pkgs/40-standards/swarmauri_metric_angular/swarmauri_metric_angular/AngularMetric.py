from math import atan2, isclose, isfinite, sqrt
from typing import Literal, Sequence

from swarmauri_base.ComponentBase import ComponentBase
from swarmauri_base.metrics.MetricBase import MetricBase
from swarmauri_base.metrics.MetricChecksMixin import MetricChecksMixin
from swarmauri_base.vectors.VectorBase import VectorBase


@ComponentBase.register_type(MetricBase, "AngularMetric")
class AngularMetric(MetricChecksMixin, MetricBase):
    """Angular distance in radians on the unit sphere."""

    type: Literal["AngularMetric"] = "AngularMetric"

    def _norm(self, vector: Sequence[float]) -> float:
        values = VectorBase(value=list(vector))
        if not all(isfinite(value) for value in values.value):
            raise ValueError("angular distance requires finite vectors")
        return sqrt(values.dot(values))

    def _same_point(self, x: Sequence[float], y: Sequence[float]) -> bool:
        return tuple(x) == tuple(y)

    def distance(self, x: Sequence[float], y: Sequence[float]) -> float:
        if not len(x) or len(x) != len(y):
            raise ValueError("vectors must have the same positive dimension")
        if not all(isclose(self._norm(v), 1, rel_tol=1e-12) for v in (x, y)):
            raise ValueError("angular distance requires unit vectors")
        # Use the half-angle form near coincidence and antipodes.
        difference = [a - b for a, b in zip(x, y)]
        total = [a + b for a, b in zip(x, y)]
        return 2 * atan2(self._norm(difference), self._norm(total))
