from typing import Literal
from swarmauri_base.ComponentBase import ComponentBase
from swarmauri_base.similarities.SimilarityBase import SimilarityBase
from math import log
from swarmauri_divergence_jensen_shannon import JensenShannonDivergence


@ComponentBase.register_type(SimilarityBase, "JensenShannonSimilarity")
class JensenShannonSimilarity(SimilarityBase):
    """Compare aligned probabilities with Jensen-Shannon
    similarity."""

    type: Literal["JensenShannonSimilarity"] = "JensenShannonSimilarity"

    def similarity(self, x, y):
        d = JensenShannonDivergence().evaluate(x, y)
        return 1 - d / log(2)
