from typing import Literal
from swarmauri_base.ComponentBase import ComponentBase
from swarmauri_base.pseudometrics.PairwisePseudometricBase import (
    PairwisePseudometricBase,
)
import numpy as np
from pydantic import field_validator
from swarmauri_base.measurements.pairwise import coordinate_delta, coordinates

from swarmauri_base.pseudometrics.PseudometricBase import PseudometricBase


@ComponentBase.register_type(PseudometricBase, "ProjectionPseudometric")
class ProjectionPseudometric(PairwisePseudometricBase):
    """Compare vectors after a rectangular linear projection."""

    type: Literal["ProjectionPseudometric"] = "ProjectionPseudometric"

    matrix: tuple[tuple[float, ...], ...]

    @field_validator("matrix")
    @classmethod
    def validate_matrix(cls, value):
        m = np.asarray(value)
        if m.ndim != 2 or not m.size or not np.isfinite(m).all():
            raise ValueError("Expected a nonempty finite matrix")

        return value

    def distance(self, x, y):
        delta = np.array(
            [coordinate_delta(a, b) for a, b in coordinates(x, y)], dtype=float
        )
        transformed = np.asarray(self.matrix) @ delta
        return float(np.linalg.norm(transformed))
