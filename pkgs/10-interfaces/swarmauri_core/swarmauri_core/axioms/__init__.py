"""Declarative obligations. Membership never implies verification."""

from abc import ABC, abstractmethod
from enum import Enum
from typing import Protocol, TypeVar


class Property(str, Enum):
    NONNEGATIVE = "nonnegative"
    ZERO_DIAGONAL = "zero_diagonal"
    SEPARATION = "separation"
    SYMMETRY = "symmetry"
    TRIANGLE = "triangle"
    UNIT_DIAGONAL = "unit_diagonal"
    UNIT_SEPARATION = "unit_separation"
    UNIT_RANGE = "unit_range"
    SIGNED_RANGE = "signed_range"
    POSITIVE_SEMIDEFINITE = "positive_semidefinite"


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


def supported_contracts(properties: frozenset[Property]) -> frozenset[str]:
    """Use only properties proved for this operation and domain."""
    return frozenset(
        code for code, required in CONTRACTS.items() if required <= properties
    )


P = Property


class IDissimilarity:
    required = frozenset({P.NONNEGATIVE, P.ZERO_DIAGONAL})


class IDivergence(IDissimilarity, ABC):
    """Directed comparison on a domain where zero implies equality."""

    @abstractmethod
    def distance(self, x, y) -> float:
        """Measure the cost of representing x by y."""

    def divergence(self, x, y) -> float:
        return self.distance(x, y)

    required = IDissimilarity.required | {P.SEPARATION}


class IPseudosemimetric(IDissimilarity):
    required = IDissimilarity.required | {P.SYMMETRY}


class ISemimetric(IDivergence):
    required = IDivergence.required | {P.SYMMETRY}


bounded = frozenset({P.UNIT_RANGE, P.UNIT_DIAGONAL, P.SYMMETRY})


class IQuasipseudometric(IDissimilarity):
    required = IDissimilarity.required | {P.TRIANGLE}


CONTRACTS = {
    "divergence": IDivergence.required,
    "quasipseudometric": IQuasipseudometric.required,
    "dissimilarity": IDissimilarity.required,
    "M": ISemimetric.required | {P.TRIANGLE},
    "P": IPseudosemimetric.required | {P.TRIANGLE},
    "Q": IDivergence.required | {P.TRIANGLE},
    "U": IPseudosemimetric.required,
    "D": ISemimetric.required,
    "B": bounded,
    "S": bounded | {P.UNIT_SEPARATION},
    "C": frozenset({P.SIGNED_RANGE, P.UNIT_DIAGONAL, P.SYMMETRY}),
}
