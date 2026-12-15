from typing import Literal
from swarmauri_base.ComponentBase import ComponentBase
from swarmauri_base.semimetrics.SemimetricBase import SemimetricBase
from swarmauri_base.divergences.mixins import ProbabilityValidationMixin
from math import fsum, sqrt


@ComponentBase.register_type(SemimetricBase, "SquaredHellingerSemimetric")
class SquaredHellingerSemimetric(ProbabilityValidationMixin, SemimetricBase):
    """Compare aligned probability vectors with squared Hellinger values
    from zero to one."""

    type: Literal["SquaredHellingerSemimetric"] = "SquaredHellingerSemimetric"

    def distance(self, x, y):
        p, q = self.probabilities(x, y)
        return fsum((sqrt(a) - sqrt(b)) ** 2 for a, b in zip(p, q)) / 2
