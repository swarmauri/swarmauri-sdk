"""Conformance checks for the twelve legacy imports and their canonical operations."""

from importlib import import_module
from math import pi
import pytest


@pytest.mark.unit
@pytest.mark.parametrize(
    "module, symbol, owner, provider, a, b, x, y, expected",
    [
        (
            "canberra",
            "CanberraDistance",
            "metric_canberra",
            "CanberraMetric",
            [0, 1],
            [0, 3],
            [0, 1],
            [0, 3],
            0.5,
        ),
        (
            "chebyshev",
            "ChebyshevDistance",
            "metric_supremum",
            "SupremumMetric",
            [1, 4],
            [4, 3],
            [1, 4],
            [4, 3],
            3,
        ),
        (
            "chi_squared",
            "ChiSquaredDistance",
            "semimetric_chi_squared",
            "ChiSquaredSemimetric",
            [1],
            [3],
            [1],
            [3],
            0.5,
        ),
        (
            "cosine",
            "CosineDistance",
            "similarity_cosine",
            "CosineSimilarity",
            [1, 0],
            [-1, 0],
            [1, 0],
            [-1, 0],
            2,
        ),
        (
            "euclidean",
            "EuclideanDistance",
            "metric_euclidean",
            "EuclideanMetric",
            [0, 0],
            [3, 4],
            [0, 0],
            [3, 4],
            5,
        ),
        (
            "haversine",
            "HaversineDistance",
            "metric_haversine",
            "HaversineMetric",
            [0, 0],
            [0, 90],
            [0, 0],
            [0, 90],
            6371 * pi / 2,
        ),
        (
            "jaccard_index",
            "JaccardIndexDistance",
            "metric_jaccard",
            "JaccardMetric",
            [1, 2],
            [2, 1],
            {1, 2},
            {1, 2},
            0,
        ),
        (
            "levenshtein",
            "LevenshteinDistance",
            "metric_levenshtein",
            "LevenshteinMetric",
            [65.1],
            [65.2],
            "A",
            "A",
            0,
        ),
        (
            "manhattan",
            "ManhattanDistance",
            "metric_lp",
            "LpMetric",
            [0, 0],
            [3, 4],
            [0, 0],
            [3, 4],
            7,
        ),
        (
            "minkowski",
            "MinkowskiDistance",
            "metric_lp",
            "LpMetric",
            [0, 0],
            [3, 4],
            [0, 0],
            [3, 4],
            5,
        ),
        (
            "sorensen_dice",
            "SorensenDiceDistance",
            "semimetric_sorensen_dice",
            "SorensenDiceSemimetric",
            [0, 1],
            [0, 2],
            {1},
            {1},
            0,
        ),
        (
            "squared_euclidean",
            "SquaredEuclideanDistance",
            "semimetric_squared_euclidean",
            "SquaredEuclideanSemimetric",
            [0, 0],
            [3, 4],
            [0, 0],
            [3, 4],
            25,
        ),
    ],
)
def test_adapter(module, symbol, owner, provider, a, b, x, y, expected):
    from swarmauri_vector_default import Vector
    from swarmauri_core.geo_stores import GeoPoint

    old = getattr(import_module("swarmauri_distance_" + module), symbol)()
    cls = getattr(import_module("swarmauri_" + owner), provider)
    assert old.distance(Vector(value=a), Vector(value=b)) == pytest.approx(expected)
    assert type(old).model_validate_json(old.model_dump_json()).type == old.type
    if module == "haversine":
        value = cls(radius_m=6371000).distance(GeoPoint(*x), GeoPoint(*y)) / 1000
    elif module == "cosine":
        value = cls().dissimilarity(x, y)
    elif owner == "metric_lp":
        value = cls(p=1 if module == "manhattan" else 2).distance(x, y)
    else:
        value = cls().distance(x, y)
    assert value == pytest.approx(expected)
