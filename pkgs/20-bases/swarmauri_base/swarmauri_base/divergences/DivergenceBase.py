from abc import abstractmethod
from typing import Literal
from swarmauri_core.axioms import IDivergence
from swarmauri_base.ComponentBase import ComponentBase, ResourceTypes
from swarmauri_base.measurements.pairwise import PairwiseOperations
from .mixins import DivergenceMixin, SymmetrizationMixin


@ComponentBase.register_model()
class DivergenceBase(
    DivergenceMixin,
    SymmetrizationMixin,
    PairwiseOperations,
    IDivergence,
    ComponentBase,
):
    """Shared pairwise operations for divergences."""

    resource: str | None = ResourceTypes.DIVERGENCE.value
    type: Literal["DivergenceBase"] = "DivergenceBase"

    @abstractmethod
    def distance(self, x, y) -> float:
        """Compare operands in the supplied order."""
