"""Axioms runtime enums."""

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
