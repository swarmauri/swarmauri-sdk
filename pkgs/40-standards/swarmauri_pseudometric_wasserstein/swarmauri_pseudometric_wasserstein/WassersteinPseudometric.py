"""Pull back the empirical Wasserstein metric to raw observations."""

from collections.abc import Sequence
from math import isclose
from typing import Any, Literal

from swarmauri_base.ComponentBase import ComponentBase
from swarmauri_base.pseudometrics.PseudometricBase import PseudometricBase
from swarmauri_metric_wasserstein import EmpiricalMeasure, WassersteinMetric


def _measure(samples: Any) -> EmpiricalMeasure:
    return EmpiricalMeasure(getattr(samples, "value", samples))


@ComponentBase.register_type(PseudometricBase, "WassersteinPseudometric")
class WassersteinPseudometric(PseudometricBase):
    """Distinct sequences or SDK vectors can describe the same measure."""

    type: Literal["WassersteinPseudometric"] = "WassersteinPseudometric"

    def distance(self, x: Any, y: Any) -> float:
        return WassersteinMetric.distance(_measure(x), _measure(y))

    def distances(self, x: Any, ys: Sequence[Any]) -> list[float]:
        measure = _measure(x)
        return [WassersteinMetric.distance(measure, _measure(y)) for y in ys]

    def similarity(self, x: Any, y: Any) -> float:
        return 1 / (1 + self.distance(x, y))

    def similarities(self, x: Any, ys: Sequence[Any]) -> list[float]:
        return [1 / (1 + d) for d in self.distances(x, ys)]

    def check_non_negativity(self, x: Any, y: Any) -> bool:
        return self.distance(x, y) >= 0

    def check_weak_identity(self, x: Any, y: Any) -> bool:
        return self.distance(x, x) == self.distance(y, y) == 0

    def check_symmetry(self, x: Any, y: Any) -> bool:
        return self.distance(x, y) == self.distance(y, x)

    def check_triangle_inequality(self, x: Any, y: Any, z: Any) -> bool:
        direct = self.distance(x, z)
        via = self.distance(x, y) + self.distance(y, z)
        return direct <= via or isclose(direct, via)
