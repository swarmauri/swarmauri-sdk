from abc import abstractmethod
from swarmauri_core.measurements.types import ProbabilityVector
from .IDivergence import IDivergence


class IProbabilityDivergence(IDivergence):
    """Compare two aligned, nonempty ProbabilityVector values."""

    @abstractmethod
    def evaluate(
        self, x: ProbabilityVector, y: ProbabilityVector
    ) -> float: ...
