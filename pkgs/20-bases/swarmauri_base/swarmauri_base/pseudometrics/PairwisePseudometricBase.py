from abc import abstractmethod
from swarmauri_base.measurements.pairwise import PairwiseOperations
from .PseudometricBase import PseudometricBase


class PairwisePseudometricBase(PairwiseOperations, PseudometricBase):
    """Supply diagnostics for pseudometrics implemented by a scalar distance."""

    @abstractmethod
    def distance(self, x, y) -> float:
        """Compare two elements, allowing equivalent representations."""

    def check_triangle_inequality(self, x, y, z):
        return self.distance(x, z) <= self.distance(x, y) + self.distance(y, z)

    def check_weak_identity(self, x, y):
        return self.distance(x, x) == self.distance(y, y) == 0
