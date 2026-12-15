"""Directed pairwise measurements satisfying the triangle inequality."""

from abc import abstractmethod
from typing import Generic, TypeVar
from swarmauri_core.axioms import CONTRACTS, IDivergence

X = TypeVar("X")


class IQuasimetric(IDivergence, Generic[X]):
    """Nonnegative and triangular, zero exactly on the diagonal."""

    required = CONTRACTS["Q"]

    @abstractmethod
    def distance(self, x: X, y: X) -> float:
        """Measure the directed cost from x to y."""

    @abstractmethod
    def check_triangle_inequality(self, x: X, y: X, z: X) -> bool:
        """Compare the direct cost with the directed path through y."""
