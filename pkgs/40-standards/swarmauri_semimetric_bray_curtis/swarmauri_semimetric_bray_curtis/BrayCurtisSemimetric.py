from typing import Literal
from swarmauri_base.ComponentBase import ComponentBase
from swarmauri_base.semimetrics.SemimetricBase import SemimetricBase
from math import fsum
from swarmauri_base.measurements.pairwise import coordinates


@ComponentBase.register_type(SemimetricBase, "BrayCurtisSemimetric")
class BrayCurtisSemimetric(SemimetricBase):
    """Compare nonnegative abundance vectors with zero distance for two
    empty samples."""

    type: Literal["BrayCurtisSemimetric"] = "BrayCurtisSemimetric"

    def distance(self, x, y):
        pairs = list(coordinates(x, y))
        if any(min(a, b) < 0 for a, b in pairs):
            raise ValueError("Expected nonnegative abundances")
        scale = max((max(a, b) for a, b in pairs), default=0)
        if not scale:
            return 0.0
        total = fsum(a / scale + b / scale for a, b in pairs)
        return fsum(abs(a - b) / scale for a, b in pairs) / total
