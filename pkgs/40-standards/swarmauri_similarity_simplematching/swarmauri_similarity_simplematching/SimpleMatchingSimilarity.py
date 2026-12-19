from typing import Literal
from swarmauri_base.ComponentBase import ComponentBase
from swarmauri_base.similarities.SimilarityBase import SimilarityBase


@ComponentBase.register_type(SimilarityBase, "SimpleMatchingSimilarity")
class SimpleMatchingSimilarity(SimilarityBase):
    """Measure the fraction of matching coordinates."""

    type: Literal["SimpleMatchingSimilarity"] = "SimpleMatchingSimilarity"

    def similarity(self, x, y):
        pairs = list(zip(x, y, strict=True))
        if not pairs:
            raise ValueError("Empty input")
        d = sum(a != b for a, b in pairs) / len(pairs)
        return 1 - d
