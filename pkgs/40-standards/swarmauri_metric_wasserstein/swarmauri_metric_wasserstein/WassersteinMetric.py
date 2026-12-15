"""One-dimensional W1 on empirical probability measures."""

from collections import Counter
from collections.abc import Iterable
from dataclasses import dataclass
from fractions import Fraction
from numbers import Real
from typing import Literal

from swarmauri_base.ComponentBase import ComponentBase
from swarmauri_base.metrics.MetricBase import MetricBase
from swarmauri_base.metrics.MetricChecksMixin import MetricChecksMixin


@dataclass(frozen=True, init=False)
class EmpiricalMeasure:
    """Probability masses invariant to ordering and uniform replication."""

    masses: tuple[tuple[Fraction, Fraction], ...]

    def __init__(self, samples: Iterable[Real]):
        if isinstance(samples, (str, bytes)):
            raise TypeError("Expected real observations")
        counts: Counter[Fraction] = Counter()
        for value in samples:
            if not isinstance(value, Real) or isinstance(value, bool):
                raise TypeError("Expected real observations")
            try:
                counts[Fraction(value)] += 1
            except (OverflowError, ValueError) as exc:
                raise ValueError("Observations must be finite") from exc
        total = counts.total()
        if not total:
            raise ValueError("At least one observation is required")
        object.__setattr__(
            self,
            "masses",
            tuple(
                (point, Fraction(count, total))
                for point, count in sorted(counts.items())
            ),
        )


@ComponentBase.register_type(MetricBase, "WassersteinMetric")
class WassersteinMetric(MetricChecksMixin, MetricBase):
    """Integrate the absolute difference of two empirical CDFs."""

    type: Literal["WassersteinMetric"] = "WassersteinMetric"

    @staticmethod
    def distance(x: EmpiricalMeasure, y: EmpiricalMeasure) -> float:
        if not isinstance(x, EmpiricalMeasure) or not isinstance(
            y, EmpiricalMeasure
        ):
            raise TypeError(
                "WassersteinMetric requires two EmpiricalMeasure objects"
            )
        jumps = Counter(dict(x.masses))
        jumps.subtract(dict(y.masses))
        area = balance = Fraction(0)
        previous = min(jumps)
        for point in sorted(jumps):
            # The signed CDF difference is constant up to the next jump.
            area += abs(balance) * (point - previous)
            balance += jumps[point]
            previous = point
        result = float(area)
        if area and not result:
            raise ArithmeticError(
                "Positive Wasserstein distance underflows float"
            )
        return result
