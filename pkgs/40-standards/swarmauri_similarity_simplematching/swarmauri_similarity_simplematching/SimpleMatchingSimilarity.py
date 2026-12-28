from typing import Literal
from swarmauri_core.similarities.IBinaryVectorSimilarity import (
    IBinaryVectorSimilarity,
)
from swarmauri_core.measurements.types import BinaryVector
from swarmauri_base.ComponentBase import ComponentBase
from swarmauri_base.similarities.SimilarityBase import SimilarityBase


@ComponentBase.register_type(SimilarityBase, "SimpleMatchingSimilarity")
class SimpleMatchingSimilarity(SimilarityBase, IBinaryVectorSimilarity):
    """Measure the fraction of matching coordinates."""

    type: Literal["SimpleMatchingSimilarity"] = "SimpleMatchingSimilarity"

    def check_bounded(self) -> bool:
        """Scores for valid inputs lie in the unit interval."""
        return True

    def similarity(self, x, y):
        pairs = list(zip(x, y, strict=True))
        if not pairs:
            raise ValueError("Empty input")
        d = sum(a != b for a, b in pairs) / len(pairs)
        return 1 - d

    def evaluate(self, left: BinaryVector, right: BinaryVector) -> float:
        return self.similarity(left, right)
