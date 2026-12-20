from abc import abstractmethod
from swarmauri_core.measurements.types import RealVector
from .IMetric import IMetric


class IRealVectorMetric(IMetric):
    """Compare two aligned, nonempty RealVector values."""

    @abstractmethod
    def evaluate(self, x: RealVector, y: RealVector) -> float: ...
