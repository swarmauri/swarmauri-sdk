import pytest

from swarmauri_vectorstorecomparator_cosine import CosineSimilarityComparator


@pytest.mark.unit
def test_top_k_ranks_parallel_vectors_first():
    with pytest.warns(FutureWarning, match="SimilarityVectorStoreComparator"):
        comparator = CosineSimilarityComparator()
    assert comparator.top_k_indices([1, 0], [[0, 1], [2, 0], [-1, 0]], 2) == [
        1,
        0,
    ]
