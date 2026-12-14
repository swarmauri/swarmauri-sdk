import warnings

from swarmauri_base.vector_stores.VectorStoreComparator import (
    SimilarityVectorStoreComparator,
)

from swarmauri_similarity_cosine import CosineSimilarity


class CosineSimilarityComparator(SimilarityVectorStoreComparator):
    """Compatibility wrapper for existing cosine retrieval callers."""

    def __init__(self):
        warnings.warn(
            "CosineSimilarityComparator is deprecated. Use "
            "SimilarityVectorStoreComparator(CosineSimilarity()) instead.",
            FutureWarning,
            stacklevel=2,
        )
        super().__init__(CosineSimilarity())
