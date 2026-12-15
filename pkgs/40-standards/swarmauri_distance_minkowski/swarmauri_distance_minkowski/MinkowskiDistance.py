from typing import List, Literal
from swarmauri_base.measurements.pairwise import lp
from pydantic import Field
from swarmauri_vector_default import Vector
from swarmauri_base.distances.DistanceBase import DistanceBase
from swarmauri_base.ComponentBase import ComponentBase
import warnings

warnings.warn(
    "This distance class will be deprecated in v0.12.0",
    DeprecationWarning,
    stacklevel=2,
)


@ComponentBase.register_type(DistanceBase, "MinkowskiDistance")
class MinkowskiDistance(DistanceBase):
    """
    Implementation of the IDistanceSimiliarity interface using the Minkowski
    distance metric.
    Minkowski distance is a generalized metric form that includes Euclidean
    distance,
    Manhattan distance, and others depending on the order (p) parameter.

    The class provides methods to compute the Minkowski distance between two
    vectors.

    Parameters:
    - p (int): The order of the Minkowski distance. p=2 corresponds to the
      Euclidean distance,
               while p=1 corresponds to the Manhattan distance. Default is 2.
    """

    type: Literal["MinkowskiDistance"] = "MinkowskiDistance"
    p: int = Field(default=2, ge=1)

    def distance(self, vector_a: Vector, vector_b: Vector) -> float:
        """
        Computes the Minkowski distance between two vectors.

        Args:
            vector_a (Vector): The first vector in the comparison.
            vector_b (Vector): The second vector in the comparison.

        Returns:
            float: The computed Minkowski distance between vector_a and
            vector_b.
        """
        # Check if both vectors have the same dimensionality
        if vector_a.shape != vector_b.shape:
            raise ValueError("Vectors must have the same dimensionality.")

        # Extract data from Vector instances
        data_a = vector_a.value
        data_b = vector_b.value

        # Calculate and return the Minkowski distance
        return lp(data_a, data_b, p=self.p)

    def similarity(self, vector_a: Vector, vector_b: Vector) -> float:
        """
        Compute the similarity between two vectors based on the Minkowski
        distance.
        The similarity is inversely related to the distance.

        Args:
            vector_a (Vector): The first vector to compare for similarity.
            vector_b (Vector): The second vector to compare with the first
            vector.

        Returns:
            float: A similarity score between vector_a and vector_b.
        """
        dist = self.distance(vector_a, vector_b)
        return 1 / (1 + dist)  # An example similarity score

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
