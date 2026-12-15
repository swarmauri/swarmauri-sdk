from swarmauri_semimetric_sorensen_dice import SorensenDiceSemimetric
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


@ComponentBase.register_type(DistanceBase, "SorensenDiceDistance")
class SorensenDiceDistance(DistanceBase):
    """
    Implementing a concrete Vector Store class for calculating Sörensen-Dice
    Index Distance.
    The Sörensen-Dice Index, or Dice's coefficient, is a measure of the
    similarity between two sets.
    """

    type: Literal["SorensenDiceDistance"] = "SorensenDiceDistance"

    def distance(self, vector_a: Vector, vector_b: Vector) -> float:
        """
        Compute the Sörensen-Dice distance between two vectors.

        Args:
            vector_a (List[float]): The first vector in the comparison.
            vector_b (List[float]): The second vector in the comparison.

        Returns:
            float: The computed Sörensen-Dice distance between vector_a and
            vector_b.
        """
        return SorensenDiceSemimetric().distance(
            {i for i, x in enumerate(vector_a.value) if x},
            {i for i, x in enumerate(vector_b.value) if x},
        )

    def distances(
        self, vector_a: Vector, vectors_b: List[Vector]
    ) -> List[float]:
        distances = [
            self.distance(vector_a, vector_b) for vector_b in vectors_b
        ]
        return distances

    def similarity(
        self, vector_a: Vector, vectors_b: List[Vector]
    ) -> List[float]:
        raise NotImplementedError(
            "Similarity calculation is not implemented for "
            "SorensenDiceDistance."
        )

    def similarities(
        self, vector_a: Vector, vectors_b: List[Vector]
    ) -> List[float]:
        raise NotImplementedError(
            "Similarity calculation is not implemented for "
            "SorensenDiceDistance."
        )

    def __init__(self, *args, **kwargs):
        warnings.warn(
            (
                "SorensenDiceDistance is deprecated and will be removed from "
                "the active workspace by v0.12.0."
            ),
            DeprecationWarning,
            stacklevel=2,
        )
        super().__init__(*args, **kwargs)
