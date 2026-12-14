import pytest

from swarmauri_vectorstorecomparator_cosine import CosineSimilarityComparator


@pytest.mark.unit
def test_top_k_ranks_parallel_vectors_first():
    with pytest.warns(FutureWarning, match="VectorStoreRetrieveMixin"):
        comparator = CosineSimilarityComparator()
    assert comparator.score([1, 0], [2, 0]) == 1.0
    assert comparator.score_many([1, 0], [[0, 1], [2, 0]]) == [0.0, 1.0]
    assert comparator.top_k_indices([1, 0], [[0, 1], [2, 0], [-1, 0]], 2) == [
        1,
        0,
    ]
