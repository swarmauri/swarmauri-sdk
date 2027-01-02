from typing import Literal
from swarmauri_base.ComponentBase import ComponentBase
from swarmauri_base.measurements.MeasurementBase import MeasurementBase

from swarmauri_base.measurements.MeasurementCalculateMixin import (
    MeasurementCalculateMixin,
)
from collections import Counter
from dataclasses import dataclass
from functools import lru_cache
from itertools import combinations, permutations
from math import erfc, isfinite, sqrt, factorial


@dataclass(frozen=True)
class MannKendallResult:
    statistic: int
    variance: float
    p_value: float
    method: str


def score(values):
    return sum((b > a) - (b < a) for a, b in combinations(values, 2))


@lru_cache(maxsize=128)
def distribution(counts):
    # Repeated arrangements have identical multiplicity for fixed tie counts.
    ranks = [i for i, n in enumerate(counts) for _ in range(n)]
    return Counter(abs(score(order)) for order in permutations(ranks))


@ComponentBase.register_type(MeasurementBase, "MannKendallMeasurement")
class MannKendallMeasurement(MeasurementBase, MeasurementCalculateMixin):
    """Test for monotonic trend in an ordered series."""

    type: Literal["MannKendallMeasurement"] = "MannKendallMeasurement"

    unit: str = "signed pairs"

    def calculate(self, values) -> int:
        if len(values) < 2 or any(
            type(v) not in (int, float) or not isfinite(v) for v in values
        ):
            raise ValueError("Expected two or more finite observations")
        s = score(values)
        self.update(s)
        return s

    def evaluate(self, values) -> int:
        return self.calculate(values)

    def test(self, values) -> MannKendallResult:
        s = self.calculate(values)
        n = len(values)
        counts = tuple(sorted(Counter(values).values()))

        def weight(k):
            return k * (k - 1) * (2 * k + 5)

        variance = (weight(n) - sum(map(weight, counts))) / 18
        if not variance:
            return MannKendallResult(s, 0.0, 1.0, "constant")
        if n <= 8:
            hist = distribution(counts)
            p = sum(
                n_perm for k, n_perm in hist.items() if k >= abs(s)
            ) / factorial(n)
            return MannKendallResult(s, variance, p, "exact")
        z = max(0, abs(s) - 1) / sqrt(variance)
        return MannKendallResult(s, variance, erfc(z / sqrt(2)), "normal")
