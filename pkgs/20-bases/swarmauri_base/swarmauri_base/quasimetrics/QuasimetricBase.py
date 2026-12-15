from typing import Literal
from swarmauri_core.quasimetrics import IQuasimetric
from swarmauri_base.ComponentBase import ComponentBase, ResourceTypes
from swarmauri_base.measurements.pairwise import PairwiseOperations


@ComponentBase.register_model()
class QuasimetricBase(PairwiseOperations, ComponentBase, IQuasimetric):
    """Evaluate directed costs without interchanging the two operands."""

    resource: str | None = ResourceTypes.QUASIMETRIC.value
    type: Literal["QuasimetricBase"] = "QuasimetricBase"

    def check_triangle_inequality(self, x, y, z) -> bool:
        return self.distance(x, z) <= self.distance(x, y) + self.distance(y, z)
