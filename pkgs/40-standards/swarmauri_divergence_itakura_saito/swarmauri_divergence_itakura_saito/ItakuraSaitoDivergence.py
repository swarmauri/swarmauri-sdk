from typing import Literal
from swarmauri_base.ComponentBase import ComponentBase
from swarmauri_base.divergences.DivergenceBase import DivergenceBase
from math import fsum, log, log1p
from swarmauri_base.measurements.pairwise import coordinates


@ComponentBase.register_type(DivergenceBase, "ItakuraSaitoDivergence")
class ItakuraSaitoDivergence(DivergenceBase):
    """Compare strictly positive finite power spectra using scale
    invariant directed costs."""

    type: Literal["ItakuraSaitoDivergence"] = "ItakuraSaitoDivergence"

    def evaluate(self, x, y):
        terms = []
        for a, b in coordinates(x, y):
            if min(a, b) <= 0:
                raise ValueError("Expected positive spectra")
            delta = (a - b) / b
            if abs(delta) < 1e-5:
                terms.append(delta**2 * (0.5 - delta / 3 + delta**2 / 4))
            elif abs(delta) < 0.5:
                terms.append(delta - log1p(delta))
            else:
                terms.append(delta - (log(a) - log(b)))
        return max(fsum(terms), 0.0)
