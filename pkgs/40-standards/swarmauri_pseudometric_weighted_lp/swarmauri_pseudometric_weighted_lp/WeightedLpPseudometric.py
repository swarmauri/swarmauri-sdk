from typing import Literal
from swarmauri_base.ComponentBase import ComponentBase
from swarmauri_base.pseudometrics.PairwisePseudometricBase import (
    PairwisePseudometricBase,
)
from pydantic import Field
from typing import Annotated
from math import fsum
from swarmauri_base.measurements.pairwise import coordinates, _difference

from swarmauri_base.pseudometrics.PseudometricBase import PseudometricBase


@ComponentBase.register_type(PseudometricBase, "WeightedLpPseudometric")
class WeightedLpPseudometric(PairwisePseudometricBase):
    """Select features with finite nonnegative weights and a finite
    exponent of at least one."""

    type: Literal["WeightedLpPseudometric"] = "WeightedLpPseudometric"

    weights: tuple[Annotated[float, Field(ge=0, allow_inf_nan=False)], ...]
    p: float = Field(default=2, ge=1, allow_inf_nan=False)

    def distance(self, x, y):
        # Absorb each weight before scaling so the power sum stays bounded.
        terms = [
            w ** (1 / self.p) * _difference(a, b)
            for w, (a, b) in zip(self.weights, coordinates(x, y), strict=True)
            if w
        ]
        scale = max(terms, default=0)
        if not scale or scale == float("inf"):
            return float(scale)
        return scale * fsum((d / scale) ** self.p for d in terms) ** (
            1 / self.p
        )
