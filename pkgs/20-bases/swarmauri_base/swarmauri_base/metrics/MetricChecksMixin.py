"""Reusable numerical checks for metrics with a typed input domain."""

from abc import abstractmethod
from math import isclose

from swarmauri_base.measurements.pairwise import DistanceCompatibilityMixin
from typing import Any, Sequence


class MetricChecksMixin(DistanceCompatibilityMixin):
    """Default batch and axiom checks for a distance implementation."""

    @abstractmethod
    def distance(self, x: Any, y: Any) -> float:
        raise NotImplementedError

    def distances(self, x: Any, ys: Sequence[Any]) -> list[float]:
        return [self.distance(x, y) for y in ys]

    def _same_point(self, x: Any, y: Any) -> bool:
        return x == y

    def check_non_negativity(self, x: Any, y: Any) -> bool:
        return self.distance(x, y) >= 0

    def check_identity_of_indiscernibles(self, x: Any, y: Any) -> bool:
        return (self.distance(x, y) == 0) == self._same_point(x, y)

    def check_symmetry(self, x: Any, y: Any) -> bool:
        return isclose(self.distance(x, y), self.distance(y, x), rel_tol=1e-13)

    def check_triangle_inequality(self, x: Any, y: Any, z: Any) -> bool:
        direct = self.distance(x, z)
        via = self.distance(x, y) + self.distance(y, z)
        return direct <= via or isclose(
            direct, via, rel_tol=1e-13, abs_tol=1e-12
        )
