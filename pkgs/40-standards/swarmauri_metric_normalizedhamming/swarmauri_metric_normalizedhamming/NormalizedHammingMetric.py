from typing import Literal
from swarmauri_core.metrics.IBinaryVectorMetric import IBinaryVectorMetric
from swarmauri_core.measurements.types import BinaryVector
from swarmauri_base.ComponentBase import ComponentBase
from swarmauri_base.metrics.MetricBase import MetricBase


@ComponentBase.register_type(MetricBase, "NormalizedHammingMetric")
class NormalizedHammingMetric(MetricBase, IBinaryVectorMetric):
    """Measure the fraction of differing coordinates in equal
    length sequences."""

    type: Literal["NormalizedHammingMetric"] = "NormalizedHammingMetric"

    def evaluate(self, x: BinaryVector, y: BinaryVector) -> float:
        pairs = list(zip(x, y, strict=True))
        if not pairs:
            raise ValueError("Empty input")
        d = sum(a != b for a, b in pairs) / len(pairs)
        return d
