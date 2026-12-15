import warnings

from swarmauri_base.vector_stores import VectorStoreRetrieveMixin
from swarmauri_similarity_cosine import CosineSimilarity


class CosineSimilarityComparator:
    """Retain the published API during migration to direct cosine scoring."""

    ranking_direction = "descending"

    def __init__(self):
        warnings.warn(
            "CosineSimilarityComparator is deprecated. Use CosineSimilarity "
            "and VectorStoreRetrieveMixin.top_k_indices instead.",
            FutureWarning,
            stacklevel=2,
        )
        self.similarity = CosineSimilarity()

    def score(self, query, candidate) -> float:
        values = VectorStoreRetrieveMixin.vector_values
        return self.similarity.similarity(values(query), values(candidate))

    def score_many(self, query, candidates) -> list[float]:
        return VectorStoreRetrieveMixin.similarity_scores(
            self.similarity, query, candidates
        )

    def top_k_indices(self, query, candidates, top_k: int) -> list[int]:
        return VectorStoreRetrieveMixin.top_k_indices(
            self.score_many(query, candidates), top_k, descending=True
        )
