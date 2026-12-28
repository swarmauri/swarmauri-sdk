from swarmauri_metric_supremum import SupremumMetric
import warnings
from typing import List, Literal

from swarmauri_base.ComponentBase import ComponentBase
from swarmauri_base.distances.DistanceBase import DistanceBase

from swarmauri_vector_default import Vector

warnings.warn(
    "This distance class will be deprecated in v0.12.0",
    DeprecationWarning,
    stacklevel=2,
)


@ComponentBase.register_type(DistanceBase, "ChebyshevDistance")
class ChebyshevDistance(DistanceBase):
    """
    Concrete implementation of the IDistanceSimiliarity interface using the
    Chebyshev distance metric.
    Chebyshev distance is the maximum absolute distance between two vectors'
    elements.
    """

    type: Literal["ChebyshevDistance"] = "ChebyshevDistance"

    def distance(self, vector_a: Vector, vector_b: Vector) -> float:
        """
        Computes the Chebyshev distance between two vectors.

        Args:
            vector_a (Vector): The first vector in the comparison.
            vector_b (Vector): The second vector in the comparison.

        Returns:
            float: The computed Chebyshev distance between vector_a and
            vector_b.
        """
        if len(vector_a.value) != len(vector_b.value):
            raise ValueError("Expected equal dimensions")
        return SupremumMetric().distance(vector_a.value, vector_b.value)

    def similarity(self, vector_a: Vector, vector_b: Vector) -> float:
        """
        Computes the similarity between two vectors based on the Chebyshev
        distance.

        Args:
            vector_a (Vector): The first vector.
            vector_b (Vector): The second vector.

        Returns:
            float: The similarity score between the two vectors.
        """

        return 1 / (1 + self.distance(vector_a, vector_b))

    def distances(
        self, vector_a: Vector, vectors_b: List[Vector]
    ) -> List[float]:
        distances = [
            self.distance(vector_a, vector_b) for vector_b in vectors_b
        ]
        return distances

    def similarities(
        self, vector_a: Vector, vectors_b: List[Vector]
    ) -> List[float]:
        similarities = [
            self.similarity(vector_a, vector_b) for vector_b in vectors_b
        ]
        return similarities

    def __init__(self, *args, **kwargs):
        warnings.warn(
            (
                "ChebyshevDistance is deprecated and will be removed from the "
                "active workspace by v0.12.0."
            ),
            DeprecationWarning,
            stacklevel=2,
        )
        super().__init__(*args, **kwargs)
