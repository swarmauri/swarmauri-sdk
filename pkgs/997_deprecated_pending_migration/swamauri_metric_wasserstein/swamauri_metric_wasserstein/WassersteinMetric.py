from itertools import chain
from math import isfinite, isnan
from typing import List, Literal

from swarmauri_pseudometric_wasserstein import WassersteinPseudometric
from swarmauri_base.metrics.MetricBase import MetricBase
from swarmauri_vector_default import Vector


class WassersteinMetric(MetricBase):
    """Compute Wasserstein distance and derived similarity scores."""

    type: Literal["WassersteinMetric"] = "WassersteinMetric"

    @staticmethod
    def _validate_values(values_a: List[float], values_b: List[float]) -> None:
        """Validate Wasserstein input values before CDF iteration."""
        if not values_a or not values_b:
            raise ValueError(
                "Wasserstein distance requires non-empty vectors."
            )

        all_values = chain(values_a, values_b)

        if any(isnan(value) for value in all_values):
            raise ValueError(
                "Wasserstein distance does not accept NaN values."
            )

        if not all(isfinite(value) for value in chain(values_a, values_b)):
            raise ValueError(
                (
                    "Wasserstein distance requires vectors with only finite "
                    "values."
                )
            )

    def distance(self, vector_a: Vector, vector_b: Vector) -> float:
        """Compute the 1D Wasserstein distance between two vectors."""
        values_a = [float(value) for value in vector_a.value]
        values_b = [float(value) for value in vector_b.value]
        self._validate_values(values_a, values_b)

        return WassersteinPseudometric().distance(values_a, values_b)

    def similarity(self, vector_a: Vector, vector_b: Vector) -> float:
        """Compute similarity as the inverse-transformed distance."""
        dist = self.distance(vector_a, vector_b)
        return 1 / (1 + dist)

    def distances(
        self, vector_a: Vector, vectors_b: List[Vector]
    ) -> List[float]:
        """Compute Wasserstein distances against multiple vectors."""
        return [self.distance(vector_a, vector_b) for vector_b in vectors_b]

    def similarities(
        self, vector_a: Vector, vectors_b: List[Vector]
    ) -> List[float]:
        """Compute similarities against multiple vectors."""
        return [self.similarity(vector_a, vector_b) for vector_b in vectors_b]
