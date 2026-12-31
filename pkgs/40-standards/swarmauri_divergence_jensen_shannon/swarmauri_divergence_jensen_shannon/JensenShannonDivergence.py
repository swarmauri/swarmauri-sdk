from typing import Literal
from swarmauri_core.divergences.IProbabilityDivergence import (
    IProbabilityDivergence,
)
from swarmauri_core.measurements.types import ProbabilityVector
from swarmauri_base.ComponentBase import ComponentBase
from swarmauri_base.divergences.DivergenceBase import DivergenceBase
from math import fsum, log
from swarmauri_base.measurements.information import probabilities


def contribution(a, b):
    """One coordinate in nats. Expand around equality to avoid cancellation."""
    if a == b:
        return 0.0
    total = a + b
    if not a or not b:
        return total * log(2) / 2
    u = abs(a - b) / total
    if u < 0.01:
        # sum u^(2k) / ((2k-1)*2k), k >= 1
        z = u * u
        return total * z * (1 / 2 + z * (1 / 12 + z * (1 / 30 + z / 56))) / 2
    return (a * log(2 * a / total) + b * log(2 * b / total)) / 2


@ComponentBase.register_type(DivergenceBase, "JensenShannonDivergence")
class JensenShannonDivergence(DivergenceBase, IProbabilityDivergence):
    """Measure Jensen-Shannon divergence in nats for aligned
    discrete probability vectors."""

    type: Literal["JensenShannonDivergence"] = "JensenShannonDivergence"

    unit: Literal["bits", "nats"] = "nats"

    def evaluate(self, x: ProbabilityVector, y: ProbabilityVector) -> float:
        p, q = probabilities(x), probabilities(y)
        value = fsum(contribution(a, b) for a, b in zip(p, q, strict=True))
        if not value and p != q:
            raise ArithmeticError("Positive divergence underflows float")
        if self.unit == "bits":
            return min(1.0, value / log(2))
        return min(value, log(2))
