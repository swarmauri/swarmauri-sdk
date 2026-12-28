from swarmauri_metric_jaccard import JaccardMetric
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


@ComponentBase.register_type(DistanceBase, "JaccardIndexDistance")
class JaccardIndexDistance(DistanceBase):
    """
    A class implementing Jaccard Index as a similarity and distance metric
    between two vectors.
    """

    type: Literal["JaccardIndexDistance"] = "JaccardIndexDistance"

    def distance(self, vector_a: Vector, vector_b: Vector) -> float:
        """
        Computes the Jaccard distance between two vectors.

        The Jaccard distance, which is 1 minus the Jaccard similarity,
        measures dissimilarity between sample sets. It's defined as
        1 - (the intersection of the sets divided by the union of the sets).

        Args:
            vector_a (Vector): The first vector.
            vector_b (Vector): The second vector.

        Returns:
            float: The Jaccard distance between vector_a and vector_b.
        """
        return JaccardMetric().distance(
            set(vector_a.value), set(vector_b.value)
        )

    def similarity(self, vector_a: Vector, vector_b: Vector) -> float:
        """
        Computes the Jaccard similarity between two vectors.

        Args:
            vector_a (Vector): The first vector.
            vector_b (Vector): The second vector.

        Returns:
            float: Jaccard similarity score between vector_a and vector_b.
        """
        set_a = set(vector_a.value)
        set_b = set(vector_b.value)

        # Calculate the intersection and union of the two sets.
        intersection = len(set_a.intersection(set_b))
        union = len(set_a.union(set_b))

        # In case the union is zero, which means both vectors have no elements,
        # return 1.0 implying identical sets.
        if union == 0:
            return 1.0

        # Compute and return Jaccard similarity.
        return intersection / union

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
                "JaccardIndexDistance is deprecated and will be removed from "
                "the active workspace by v0.12.0."
            ),
            DeprecationWarning,
            stacklevel=2,
        )
        super().__init__(*args, **kwargs)
