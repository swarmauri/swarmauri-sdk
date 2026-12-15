from typing import Literal
from swarmauri_base.ComponentBase import ComponentBase
from swarmauri_base.semimetrics.SemimetricBase import SemimetricBase
from swarmauri_base.measurements.pairwise import squared_euclidean


@ComponentBase.register_type(SemimetricBase, "SquaredEuclideanSemimetric")
class SquaredEuclideanSemimetric(SemimetricBase):
    """Squared Euclidean semimetric on equal-length finite real vectors."""

    type: Literal["SquaredEuclideanSemimetric"] = "SquaredEuclideanSemimetric"

    def distance(self, x, y) -> float:
        return squared_euclidean(x, y)
