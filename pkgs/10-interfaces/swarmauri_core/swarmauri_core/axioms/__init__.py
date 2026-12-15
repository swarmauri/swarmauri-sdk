"""Declarative obligations. Membership never implies verification."""

from enum import Enum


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


P = Property


class IDissimilarity:
    required = frozenset({P.NONNEGATIVE, P.ZERO_DIAGONAL})


class IDivergence(IDissimilarity):
    required = IDissimilarity.required | {P.SEPARATION}


class IPseudosemimetric(IDissimilarity):
    required = IDissimilarity.required | {P.SYMMETRY}


class ISemimetric(IDivergence):
    required = IDivergence.required | {P.SYMMETRY}


class IQuasimetric(IDivergence):
    required = IDivergence.required | {P.TRIANGLE}


class PseudometricContract(IPseudosemimetric):
    required = IPseudosemimetric.required | {P.TRIANGLE}


class MetricContract(ISemimetric):
    required = ISemimetric.required | {P.TRIANGLE}


bounded = frozenset({P.UNIT_RANGE, P.UNIT_DIAGONAL, P.SYMMETRY})
CONTRACTS = {
    "M": MetricContract.required,
    "P": PseudometricContract.required,
    "Q": IQuasimetric.required,
    "U": IPseudosemimetric.required,
    "D": ISemimetric.required,
    "B": bounded,
    "S": bounded | {P.UNIT_SEPARATION},
    "C": frozenset({P.SIGNED_RANGE, P.UNIT_DIAGONAL, P.SYMMETRY}),
}
