from swarmauri_semimetric_squared_euclidean import SquaredEuclideanSemimetric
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


@ComponentBase.register_type(DistanceBase, "SquaredEuclideanDistance")
class SquaredEuclideanDistance(DistanceBase):
    """
    A concrete class for computing the squared Euclidean distance between two
    vectors.
    """

    type: Literal["SquaredEuclideanDistance"] = "SquaredEuclideanDistance"

    def distance(self, vector_a: Vector, vector_b: Vector) -> float:
        """
        Computes the squared Euclidean distance between vectors `vector_a` and
        `vector_b`.

        Parameters:
        - vector_a (Vector): The first vector in the comparison.
        - vector_b (Vector): The second vector in the comparison.

        Returns:
        - float: The computed squared Euclidean distance between vector_a and
          vector_b.
        """
        return SquaredEuclideanSemimetric().distance(
            vector_a.value, vector_b.value
        )

    def similarity(self, vector_a: Vector, vector_b: Vector) -> float:
        """
        Squared Euclidean distance is not used for calculating similarity.

        Parameters:
        - vector_a (Vector): The first vector.
        - vector_b (Vector): The second vector.

        Raises:
        - NotImplementedError: Indicates that similarity calculation is not
          implemented.
        """
        raise NotImplementedError(
            "Similarity calculation is not implemented for Squared "
            "Euclidean distance."
        )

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
        raise NotImplementedError(
            "Similarity calculation is not implemented for Squared "
            "Euclidean distance."
        )

    def __init__(self, *args, **kwargs):
        warnings.warn(
            (
                "SquaredEuclideanDistance is deprecated and will be removed "
                "from the active workspace by v0.12.0."
            ),
            DeprecationWarning,
            stacklevel=2,
        )
        super().__init__(*args, **kwargs)
