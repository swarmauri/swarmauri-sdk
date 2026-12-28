import pytest

from swarmauri_distance_cosine import CosineDistance
from swarmauri_vector_default import Vector


@pytest.mark.unit
def test_compatibility_serialization():
    distance = CosineDistance()
    assert (
        distance.id
        == CosineDistance.model_validate_json(distance.model_dump_json()).id
    )


@pytest.mark.unit
def test_compatibility_distance():
    # Canonical identity is exact for equal nonzero vectors.
    assert CosineDistance().distance(
        Vector(value=[1, 2]), Vector(value=[1, 2])
    ) == pytest.approx(0.0, abs=1e-15)
