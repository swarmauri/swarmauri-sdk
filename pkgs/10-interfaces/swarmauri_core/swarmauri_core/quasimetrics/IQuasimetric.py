"""Directed pairwise measurements satisfying the triangle inequality."""

from typing import Generic, TypeVar
from swarmauri_core.axioms import CONTRACTS, IDivergence, IQuasipseudometric

X = TypeVar("X")


class IQuasimetric(IDivergence, IQuasipseudometric, Generic[X]):
    """Nonnegative and triangular, zero exactly on the diagonal."""

    required = CONTRACTS["Q"]
