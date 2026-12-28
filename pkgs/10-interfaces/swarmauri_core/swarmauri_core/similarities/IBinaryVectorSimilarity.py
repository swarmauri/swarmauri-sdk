from abc import abstractmethod
from swarmauri_core.measurements.types import BinaryVector
from .ISimilarity import ISimilarity


class IBinaryVectorSimilarity(ISimilarity):
    """Compare two aligned, nonempty BinaryVector values."""

    @abstractmethod
    def evaluate(self, left: BinaryVector, right: BinaryVector) -> float: ...
