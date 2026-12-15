from abc import abstractmethod
from typing import Literal
from swarmauri_core.axioms import IDissimilarity
from swarmauri_base.ComponentBase import ComponentBase, ResourceTypes
from swarmauri_base.measurements.pairwise import PairwiseOperations


@ComponentBase.register_model()
class DissimilarityBase(PairwiseOperations, IDissimilarity, ComponentBase):
    """Shared pairwise operations for dissimilarities."""

    resource: str | None = ResourceTypes.DISSIMILARITY.value
    type: Literal["DissimilarityBase"] = "DissimilarityBase"

    @abstractmethod
    def distance(self, x, y) -> float:
        """Compare operands in the supplied order."""
