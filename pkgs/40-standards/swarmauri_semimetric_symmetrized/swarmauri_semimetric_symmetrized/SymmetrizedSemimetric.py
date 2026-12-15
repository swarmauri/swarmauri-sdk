from math import isfinite
from typing import Literal
from swarmauri_base.ComponentBase import ComponentBase
from swarmauri_base.semimetrics import SemimetricBase
from swarmauri_core.divergences import IDivergence


@ComponentBase.register_type(SemimetricBase, "SymmetrizedSemimetric")
class SymmetrizedSemimetric(SemimetricBase):
    """Average both directions of a divergence
    on a domain with finite costs."""

    type: Literal["SymmetrizedSemimetric"] = "SymmetrizedSemimetric"
    divergence: IDivergence

    def evaluate(self, x, y) -> float:
        forward = self.divergence.evaluate(x, y)
        reverse = self.divergence.evaluate(y, x)
        if any(not isfinite(v) or v < 0 for v in (forward, reverse)):
            raise ValueError(
                "Both directed values must be finite and nonnegative"
            )
        low, high = sorted((forward, reverse))
        return low + (high - low) / 2
