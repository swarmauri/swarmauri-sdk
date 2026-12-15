from swarmauri_similarity_cosine import CosineSimilarity
import warnings
from typing import List, Literal

import numpy as np
from numpy.linalg import norm
from swarmauri_base.ComponentBase import ComponentBase
from swarmauri_base.distances.DistanceBase import DistanceBase

from swarmauri_vector_default import Vector

warnings.warn(
    "This distance class will be deprecated in v0.12.0",
    DeprecationWarning,
    stacklevel=2,
)


@ComponentBase.register_type(DistanceBase, "CosineDistance")
class CosineDistance(DistanceBase):
    """
    Implements cosine distance calculation as an IDistanceSimiliarity
    interface.
    Cosine distance measures the cosine of the angle between two non-zero
    vectors
    of an inner product space, capturing the orientation rather than the
    magnitude
    of these vectors.
    """

    type: Literal["CosineDistance"] = "CosineDistance"

    def dot_product(self, vector_a: Vector, vector_b: Vector) -> float:
        """Compute the dot product of two vectors using their underlying
        values."""
        return np.dot(vector_a.value, vector_b.value)

    def distance(self, vector_a: Vector, vector_b: Vector) -> float:
        """
        Computes the cosine distance between two vectors: 1 - cosine
        similarity.

        Args:
            vector_a (Vector): The first vector in the comparison.
            vector_b (Vector): The second vector in the comparison.

        Returns:
            float: The computed cosine distance between vector_a and vector_b.
                   It ranges from 0 (completely similar) to 2 (completely
                   dissimilar).
        """
        a, b = vector_a.value, vector_b.value
        if norm(a) < 1e-10 or norm(b) < 1e-10:
            return 1.0
        return CosineSimilarity().dissimilarity(a, b)

    def similarity(self, vector_a: Vector, vector_b: Vector) -> float:
        """
        Computes the cosine similarity between two vectors.

        Args:
            vector_a (Vector): The first vector in the comparison.
            vector_b (Vector): The second vector in the comparison.

        Returns:
            float: The cosine similarity between vector_a and vector_b.
        """
        return 1 - self.distance(vector_a, vector_b)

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
                "CosineDistance is deprecated and will be removed from the "
                "active workspace by v0.12.0."
            ),
            DeprecationWarning,
            stacklevel=2,
        )
        super().__init__(*args, **kwargs)
