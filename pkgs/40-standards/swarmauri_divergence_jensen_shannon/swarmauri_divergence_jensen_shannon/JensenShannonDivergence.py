from typing import Literal
from swarmauri_core.divergences.IProbabilityDivergence import (
    IProbabilityDivergence,
)
from swarmauri_core.measurements.types import ProbabilityVector
from swarmauri_base.ComponentBase import ComponentBase
from swarmauri_base.divergences.DivergenceBase import DivergenceBase
from math import fsum, log
from swarmauri_base.measurements.information import probabilities


@ComponentBase.register_type(DivergenceBase, "JensenShannonDivergence")
class JensenShannonDivergence(DivergenceBase, IProbabilityDivergence):
    """Measure Jensen-Shannon divergence in nats for aligned
    discrete probability vectors."""

    type: Literal["JensenShannonDivergence"] = "JensenShannonDivergence"

    def evaluate(self, x: ProbabilityVector, y: ProbabilityVector) -> float:
        pairs = zip(probabilities(x), probabilities(y), strict=True)
        terms = []
        for a, b in pairs:
            if a == b:
                continue
            m = (a + b) / 2
            for v in (a, b):
                if v:
                    terms.append(v * (log(v) - log(m)))
        return min(log(2), max(0.0, fsum(terms) / 2))
