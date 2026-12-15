import warnings
from typing import List, Literal

import numpy as np
from swarmauri_base.ComponentBase import ComponentBase
from swarmauri_base.distances.DistanceBase import DistanceBase

from swarmauri_vector_default import Vector

warnings.warn(
    "This distance class will be deprecated in v0.12.0",
    DeprecationWarning,
    stacklevel=2,
)


@ComponentBase.register_type(DistanceBase, "CanberraDistance")
class CanberraDistance(DistanceBase):
    """
    Concrete implementation of the IDistanceSimiliarity interface using the
    Canberra distance metric.
    This class now processes Vector instances instead of raw lists.
    """

    type: Literal["CanberraDistance"] = "CanberraDistance"

    def distance(self, vector_a: Vector, vector_b: Vector) -> float:
        """
        Computes the Canberra distance between two Vector instances.

        Args:
            vector_a (Vector): The first vector in the comparison.
            vector_b (Vector): The second vector in the comparison.

        Returns:
            float: The computed Canberra distance between the vectors.
        """
        # Extract data from Vector
        data_a = np.array(vector_a.value)
        data_b = np.array(vector_b.value)

        # Checking dimensions match
        if data_a.shape != data_b.shape:
            raise ValueError("Vectors must have the same dimensionality.")

        # Computing Canberra distance
        denominator = np.abs(data_a) + np.abs(data_b)
        return float(
            np.divide(
                np.abs(data_a - data_b),
                denominator,
                where=denominator != 0,
                out=np.zeros_like(denominator, dtype=float),
            ).sum()
        )

    def similarity(self, vector_a: Vector, vector_b: Vector) -> float:
        """
        Compute similarity using the Canberra distance. Since this distance
        metric isn't
        directly interpretable as a similarity, a transformation is applied to
        map the distance
        to a similarity score.

        Args:
            vector_a (Vector): The first vector in the comparison.
            vector_b (Vector): The second vector to compare with the first
            vector.

        Returns:
            float: A similarity score between vector_a and vector_b.
        """
        # One way to derive a similarity from distance is through inversion or
        # transformation.
        # Here we use an exponential decay based on the computed distance. This
        # is a placeholder
        # that assumes closer vectors (smaller distance) are more similar.
        distance = self.distance(vector_a, vector_b)

        # Transform the distance into a similarity score
        similarity = np.exp(-distance)

        return similarity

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
