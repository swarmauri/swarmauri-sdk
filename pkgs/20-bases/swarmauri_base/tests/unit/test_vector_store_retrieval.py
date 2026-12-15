import warnings
from types import SimpleNamespace
from unittest.mock import Mock

import pytest

from swarmauri_base.vector_stores import VectorStoreRetrieveMixin


@pytest.mark.unit
@pytest.mark.parametrize(
    ("descending", "top_k", "expected"),
    [
        (True, 2, [1, 2]),
        (False, 2, [3, 0]),
        (True, 1, [1]),
        (True, 0, []),
        (False, 10, [3, 0, 1, 2]),
    ],
)
def test_top_k_indices(descending, top_k, expected):
    scores = [0.1, 0.8, 0.8, -0.5]
    assert (
        VectorStoreRetrieveMixin.top_k_indices(
            scores, top_k, descending=descending
        )
        == expected
    )


@pytest.mark.unit
def test_empty_and_invalid_top_k():
    select = VectorStoreRetrieveMixin.top_k_indices
    assert select([], 3, descending=False) == []
    with pytest.raises(ValueError, match="non-negative"):
        select([0.5], -1, descending=True)


@pytest.mark.unit
def test_similarity_scores_unwraps_vectors_before_batch_scoring():
    similarity = Mock()
    similarity.similarities.return_value = [0.0, 1.0]
    query = SimpleNamespace(to_numpy=lambda: [1, 0])
    candidates = [SimpleNamespace(value=[0, 1]), [2, 0]]
    scores = VectorStoreRetrieveMixin.similarity_scores(
        similarity, query, candidates
    )
    similarity.similarities.assert_called_once_with([1, 0], [[0, 1], [2, 0]])
    assert scores == [0.0, 1.0]


@pytest.mark.unit
def test_deprecated_distance_contract_modules_warn():
    with warnings.catch_warnings(record=True) as caught:
        warnings.simplefilter("always", DeprecationWarning)
        import importlib

        import swarmauri_core.distances.IDistanceSimilarity as deprecated_core

        import swarmauri_base.distances.DistanceBase as deprecated_base
        import swarmauri_base.distances.VisionDistanceBase as deprecated_vision

        importlib.reload(deprecated_core)
        importlib.reload(deprecated_base)
        importlib.reload(deprecated_vision)

    assert (
        len([item for item in caught if item.category is DeprecationWarning])
        >= 3
    )
