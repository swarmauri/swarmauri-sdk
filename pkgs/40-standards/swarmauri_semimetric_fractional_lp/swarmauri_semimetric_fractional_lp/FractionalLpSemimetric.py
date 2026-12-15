from typing import Literal
from swarmauri_base.ComponentBase import ComponentBase
from swarmauri_base.semimetrics.SemimetricBase import SemimetricBase
from math import fsum
from pydantic import Field
from swarmauri_base.measurements.pairwise import coordinates, _difference


@ComponentBase.register_type(SemimetricBase, "FractionalLpSemimetric")
class FractionalLpSemimetric(SemimetricBase):
    """Compare finite vectors using a fractional exponent strictly
    between zero and one."""

    type: Literal["FractionalLpSemimetric"] = "FractionalLpSemimetric"

    p: float = Field(gt=0, lt=1)

    def distance(self, x, y):
        differences = [_difference(a, b) for a, b in coordinates(x, y)]
        scale = max(differences, default=0)
        return (
            scale
            * fsum((v / scale) ** self.p for v in differences) ** (1 / self.p)
            if scale
            else 0.0
        )
