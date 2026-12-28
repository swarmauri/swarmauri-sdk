from swarmauri_metric_haversine import HaversineMetric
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


@ComponentBase.register_type(DistanceBase, "HaversineDistance")
class HaversineDistance(DistanceBase):
    """
    Concrete implementation of IDistanceSimiliarity interface using the
    Haversine formula.

    Haversine formula determines the great-circle distance between two points
    on a sphere given their
    longitudes and latitudes. This implementation is particularly useful for
    geo-spatial data.
    """

    type: Literal["HaversineDistance"] = "HaversineDistance"

    def distance(self, vector_a: Vector, vector_b: Vector) -> float:
        """
        Computes the Haversine distance between two geo-spatial points.

        Args:
            vector_a (Vector): The first point in the format [latitude,
            longitude].
            vector_b (Vector): The second point in the same format [latitude,
            longitude].

        Returns:
            float: The Haversine distance between vector_a and vector_b in
            kilometers.
        """
        from swarmauri_georecords_default import GeoPoint

        return (
            HaversineMetric(radius_m=6371000).distance(
                GeoPoint(*vector_a.value), GeoPoint(*vector_b.value)
            )
            / 1000
        )

    def similarity(self, vector_a: Vector, vector_b: Vector) -> float:
        raise NotImplementedError(
            "Similarity not implemented for Haversine distance."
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
            "Similarity not implemented for Haversine distance."
        )

    def __init__(self, *args, **kwargs):
        warnings.warn(
            (
                "HaversineDistance is deprecated and will be removed from the "
                "active workspace by v0.12.0."
            ),
            DeprecationWarning,
            stacklevel=2,
        )
        super().__init__(*args, **kwargs)
