"""Declarative obligations. Membership never implies verification."""

from swarmauri_core.measurements.arity import IPairwiseMeasurement
from abc import ABC, abstractmethod
from types import MappingProxyType
from typing import Protocol, TypeVar


X = TypeVar("X", contravariant=True)


class INonNegative(Protocol[X]):
    def check_non_negativity(self, x: X, y: X, /) -> bool: ...


class IZeroDiagonal(Protocol[X]):
    def check_zero_diagonal(self, x: X, /) -> bool: ...


class ISeparating(Protocol[X]):
    def check_separation(self, x: X, y: X, /) -> bool: ...


class ISymmetric(Protocol[X]):
    def check_symmetry(self, x: X, y: X, /) -> bool: ...


class ITriangleInequality(Protocol[X]):
    def check_triangle_inequality(self, x: X, y: X, z: X, /) -> bool: ...


class IUnitDiagonal(Protocol[X]):
    def check_unit_diagonal(self, x: X, /) -> bool: ...


class IUnitSeparating(Protocol[X]):
    def check_unit_separation(self, x: X, y: X, /) -> bool: ...


class IBounded(Protocol[X]):
    def check_bounds(
        self, x: X, y: X, lower: float, upper: float, /
    ) -> bool: ...


CONTRACTS = MappingProxyType(
    {
        "divergence": frozenset(
            {"nonnegative", "separation", "zero_diagonal"}
        ),
        "quasipseudometric": frozenset(
            {"nonnegative", "triangle", "zero_diagonal"}
        ),
        "dissimilarity": frozenset({"nonnegative", "zero_diagonal"}),
        "M": frozenset(
            {
                "nonnegative",
                "separation",
                "symmetry",
                "triangle",
                "zero_diagonal",
            }
        ),
        "P": frozenset(
            {"nonnegative", "symmetry", "triangle", "zero_diagonal"}
        ),
        "Q": frozenset(
            {"nonnegative", "separation", "triangle", "zero_diagonal"}
        ),
        "U": frozenset({"nonnegative", "symmetry", "zero_diagonal"}),
        "D": frozenset(
            {"nonnegative", "separation", "symmetry", "zero_diagonal"}
        ),
        "B": frozenset({"symmetry", "unit_diagonal", "unit_range"}),
        "S": frozenset(
            {"symmetry", "unit_diagonal", "unit_range", "unit_separation"}
        ),
        "C": frozenset({"signed_range", "symmetry", "unit_diagonal"}),
    }
)


@IPairwiseMeasurement.register
class IDissimilarity(ABC):
    """Nonnegative pairwise measurements with a zero diagonal."""

    required = CONTRACTS["dissimilarity"]

    @abstractmethod
    def evaluate(self, x, y) -> float:
        """Compare the supplied pair in order."""

    @abstractmethod
    def evaluate_many(self, xs, ys) -> list[list[float]]:
        """Evaluate the Cartesian product in input order."""


class IDivergence(IDissimilarity):
    """A dissimilarity where zero implies equality."""

    required = CONTRACTS["divergence"]


class IPseudosemimetric(IDissimilarity):
    required = CONTRACTS["U"]


class ISemimetric(IDivergence, IPseudosemimetric):
    required = CONTRACTS["D"]


class IQuasipseudometric(IDissimilarity):
    required = CONTRACTS["quasipseudometric"]
