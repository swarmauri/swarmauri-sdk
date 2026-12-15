"""Directed pairwise measurements satisfying the triangle inequality."""

from abc import ABC, abstractmethod
from typing import Generic, TypeVar
from swarmauri_core.axioms import CONTRACTS

X = TypeVar("X")


class IQuasimetric(ABC, Generic[X]):
    """Nonnegative, zero exactly on the diagonal and triangular. Symmetry is optional."""

    required = CONTRACTS["Q"]

    @abstractmethod
    def distance(self, x: X, y: X) -> float:
        """Measure the directed cost from x to y."""

    @abstractmethod
    def check_triangle_inequality(self, x: X, y: X, z: X) -> bool:
        """Compare the direct cost with the directed path through y."""
