from typing import Literal
from swarmauri_base.ComponentBase import ComponentBase
from swarmauri_base.semimetrics.SemimetricBase import SemimetricBase
from swarmauri_base.measurements.pairwise import chi_squared


@ComponentBase.register_type(SemimetricBase, "ChiSquaredSemimetric")
class ChiSquaredSemimetric(SemimetricBase):
    """Symmetric half-scaled chi-squared semimetric on nonnegative vectors."""

    type: Literal["ChiSquaredSemimetric"] = "ChiSquaredSemimetric"

    def distance(self, x, y) -> float:
        return chi_squared(x, y)
