from swarmauri_core.axioms import CONTRACTS, ISemimetric
from swarmauri_core.quasimetrics import IQuasimetric
from swarmauri_core.pseudometrics.IPseudometric import IPseudometric
from typing import Sequence, Union

from swarmauri_core.matrices.IMatrix import IMatrix
from swarmauri_core.vectors.IVector import IVector


# Define a type alias for supported metric input types
MetricInput = Union[
    int,
    float,  # Scalar values
    list[Union[int, float]],  # List of scalars
    Sequence[Union[int, float]],  # Any sequence of scalars
    IVector,  # Vector interface
    IMatrix,  # Matrix interface
    dict[str, Union[int, float]],  # Dictionary with numeric values
]

# For collections of inputs
MetricInputCollection = Union[list[MetricInput], Sequence[MetricInput]]


class IMetric(ISemimetric, IQuasimetric[MetricInput], IPseudometric):
    """A separating, symmetric, triangular pairwise dissimilarity."""

    required = CONTRACTS["M"]
