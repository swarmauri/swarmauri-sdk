from abc import abstractmethod
from typing import Literal
from swarmauri_base.ComponentBase import ComponentBase, ResourceTypes
from swarmauri_base.measurements.pairwise import PairwiseOperations
from swarmauri_core.axioms import ISemimetric


@ComponentBase.register_model()
class SemimetricBase(PairwiseOperations, ISemimetric, ComponentBase):
    """Symmetric dissimilarity separating points without a triangle requirement."""

    resource: str | None = ResourceTypes.SEMIMETRIC.value
    type: Literal["SemimetricBase"] = "SemimetricBase"

    @abstractmethod
    def distance(self, x, y) -> float: ...
