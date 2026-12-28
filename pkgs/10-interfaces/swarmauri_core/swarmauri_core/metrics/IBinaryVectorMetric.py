from abc import abstractmethod
from swarmauri_core.measurements.types import BinaryVector
from .IMetric import IMetric


class IBinaryVectorMetric(IMetric):
    """Compare two aligned, nonempty BinaryVector values."""

    @abstractmethod
    def evaluate(self, x: BinaryVector, y: BinaryVector) -> float: ...
