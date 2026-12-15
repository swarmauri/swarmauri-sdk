from abc import abstractmethod
from typing import Literal
from swarmauri_core.axioms import IPseudosemimetric
from swarmauri_base.ComponentBase import ComponentBase, ResourceTypes
from swarmauri_base.measurements.pairwise import PairwiseOperations


@ComponentBase.register_model()
class PseudosemimetricBase(
    PairwiseOperations, IPseudosemimetric, ComponentBase
):
    """Shared pairwise operations for pseudosemimetrics."""

    resource: str | None = ResourceTypes.PSEUDOSEMIMETRIC.value
    type: Literal["PseudosemimetricBase"] = "PseudosemimetricBase"

    @abstractmethod
    def distance(self, x, y) -> float:
        """Compare operands in the supplied order."""
