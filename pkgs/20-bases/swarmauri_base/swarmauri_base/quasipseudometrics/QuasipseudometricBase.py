from abc import abstractmethod
from typing import Literal
from swarmauri_core.axioms import IQuasipseudometric
from swarmauri_base.ComponentBase import ComponentBase, ResourceTypes
from swarmauri_base.measurements.pairwise import PairwiseOperations


@ComponentBase.register_model()
class QuasipseudometricBase(
    PairwiseOperations, IQuasipseudometric, ComponentBase
):
    """Shared pairwise operations for quasipseudometrics."""

    resource: str | None = ResourceTypes.QUASIPSEUDOMETRIC.value
    type: Literal["QuasipseudometricBase"] = "QuasipseudometricBase"

    @abstractmethod
    def distance(self, x, y) -> float:
        """Compare operands in the supplied order."""
