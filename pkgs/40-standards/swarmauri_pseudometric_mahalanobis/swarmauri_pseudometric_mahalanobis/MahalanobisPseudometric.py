from typing import Literal
from swarmauri_base.ComponentBase import ComponentBase
from swarmauri_base.pseudometrics.PairwisePseudometricBase import (
    PairwisePseudometricBase,
)
import numpy as np
from pydantic import field_validator
from swarmauri_base.measurements.pairwise import coordinate_delta, coordinates

from swarmauri_base.pseudometrics.PseudometricBase import PseudometricBase


@ComponentBase.register_type(PseudometricBase, "MahalanobisPseudometric")
class MahalanobisPseudometric(PairwisePseudometricBase):
    """Compare vectors using a symmetric positive semidefinite precision
    matrix."""

    type: Literal["MahalanobisPseudometric"] = "MahalanobisPseudometric"

    matrix: tuple[tuple[float, ...], ...]

    @field_validator("matrix")
    @classmethod
    def validate_matrix(cls, value):
        m = np.asarray(value)
        if m.ndim != 2 or not m.size or not np.isfinite(m).all():
            raise ValueError("Expected a nonempty finite matrix")

        if not np.array_equal(m, m.T):
            raise ValueError("Expected a symmetric matrix")
        eigenvalues = np.linalg.eigvalsh(m)
        tolerance = np.finfo(float).eps * len(m) * max(abs(eigenvalues))
        if eigenvalues.min() < -tolerance:
            raise ValueError("Expected a symmetric PSD matrix")

        return value

    def distance(self, x, y):
        delta = np.array(
            [coordinate_delta(a, b) for a, b in coordinates(x, y)], dtype=float
        )
        transformed = np.asarray(self.matrix) @ delta
        return float(np.sqrt(max(delta @ transformed, 0)))
