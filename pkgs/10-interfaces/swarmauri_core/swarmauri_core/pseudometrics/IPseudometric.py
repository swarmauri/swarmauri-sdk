from swarmauri_core.axioms import (
    CONTRACTS,
    IPseudosemimetric,
    IQuasipseudometric,
)
from swarmauri_core.matrices.IMatrix import IMatrix
from swarmauri_core.vectors.IVector import IVector

# Retain existing import aliases for distance consumers.
VectorType = IVector
MatrixType = IMatrix


class IPseudometric(IPseudosemimetric, IQuasipseudometric):
    """Symmetric and triangular, allowing zero between distinct points."""

    required = CONTRACTS["P"]
