from typing import Literal
from swarmauri_base.ComponentBase import ComponentBase
from swarmauri_base.divergences.DivergenceBase import DivergenceBase
from swarmauri_base.divergences.mixins import ProbabilityValidationMixin
from math import fsum, inf, log, exp, expm1, log1p
from pydantic import Field


@ComponentBase.register_type(DivergenceBase, "RenyiDivergence")
class RenyiDivergence(ProbabilityValidationMixin, DivergenceBase):
    """Measure information loss in nats for positive finite orders
    including the KL limit at one."""

    type: Literal["RenyiDivergence"] = "RenyiDivergence"

    alpha: float = Field(default=2, gt=0, allow_inf_nan=False)

    def evaluate(self, x, y):
        p, q = self.probabilities(x, y)
        if p == q:
            return 0.0
        if self.alpha >= 1 and any(a and not b for a, b in zip(p, q)):
            return inf
        terms = [(a, log(a) - log(b)) for a, b in zip(p, q) if a and b]
        if not terms:
            return inf
        delta = self.alpha - 1
        if not delta:
            return max(fsum(a * r for a, r in terms), 0.0)
        if abs(delta) < 1e-4 and len(terms) == sum(bool(a) for a in p):
            return max(
                log1p(fsum(a * expm1(delta * r) for a, r in terms)) / delta,
                0.0,
            )
        # Center before multiplication to support large finite orders.
        pivot = (
            max(r for a, r in terms) if delta > 0 else min(r for a, r in terms)
        )
        mass = fsum(a * exp(delta * (r - pivot)) for a, r in terms)
        return max(pivot + log(mass) / delta, 0.0)
