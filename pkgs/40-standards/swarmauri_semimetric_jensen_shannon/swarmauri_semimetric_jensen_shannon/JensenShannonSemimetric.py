from typing import Literal
from swarmauri_base.ComponentBase import ComponentBase
from swarmauri_base.semimetrics.SemimetricBase import SemimetricBase
from swarmauri_base.divergences.mixins import ProbabilityValidationMixin
from math import fsum, log


@ComponentBase.register_type(SemimetricBase, "JensenShannonSemimetric")
class JensenShannonSemimetric(ProbabilityValidationMixin, SemimetricBase):
    """Compare aligned probability vectors using Jensen-Shannon
    divergence in nats."""

    type: Literal["JensenShannonSemimetric"] = "JensenShannonSemimetric"

    def distance(self, x, y):
        p, q = self.probabilities(x, y)
        terms = []
        for a, b in zip(p, q):
            if a == b:
                continue
            if not a or not b:
                terms.append((a + b) * log(2))
                continue
            m = (a + b) / 2
            if a:
                terms.append(a * log(a / m))
            if b:
                terms.append(b * log(b / m))
        return max(0.0, fsum(terms) / 2)
