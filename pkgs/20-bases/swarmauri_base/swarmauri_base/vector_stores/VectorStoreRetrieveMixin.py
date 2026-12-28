from collections.abc import Sequence
from heapq import nlargest, nsmallest

from pydantic import BaseModel
from swarmauri_core.similarities.ISimilarity import ISimilarity
from swarmauri_core.vector_stores.IVectorStoreRetrieve import (
    IVectorStoreRetrieve,
)


class VectorStoreRetrieveMixin(IVectorStoreRetrieve, BaseModel):
    """Shared vector conversion and ranking for local retrieval."""

    @staticmethod
    def vector_values(vector):
        """Unwrap SDK vectors while accepting plain sequences and arrays."""
        to_numpy = getattr(vector, "to_numpy", None)
        if callable(to_numpy):
            try:
                return to_numpy()
            except TypeError:
                pass
        return getattr(vector, "value", vector)

    @classmethod
    def similarity_scores(
        cls, similarity: ISimilarity, query, candidates: Sequence
    ) -> list[float]:
        """Score a batch in input order using the store's similarity."""
        return similarity.similarities(
            cls.vector_values(query),
            [cls.vector_values(candidate) for candidate in candidates],
        )

    @staticmethod
    def top_k_indices(
        scores: Sequence[float], top_k: int, *, descending: bool
    ) -> list[int]:
        """Select the best scores, keeping ties in input order."""
        if top_k < 0:
            raise ValueError("top_k must be non-negative")
        select = nlargest if descending else nsmallest
        return select(top_k, range(len(scores)), key=scores.__getitem__)
