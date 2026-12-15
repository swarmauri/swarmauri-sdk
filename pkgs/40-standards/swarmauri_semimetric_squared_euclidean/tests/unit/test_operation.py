import pytest
from swarmauri_semimetric_squared_euclidean import SquaredEuclideanSemimetric


@pytest.mark.unit
def test_domain_and_serialization():
    op = SquaredEuclideanSemimetric()
    a, b = [1, 2], [4, 6]
    assert op.evaluate(a, b) == pytest.approx(25)
    assert op.distances([a, b], [b]) == [[op.distance(a, b)], [0.0]]
    assert op.check_symmetry(a, b)
    assert op.check_identity_of_indiscernibles(a, b)
    assert op.check_non_negativity(a, b)
    assert (
        op.model_validate_json(op.model_dump_json()).type
        == "SquaredEuclideanSemimetric"
    )
    with pytest.raises((TypeError, ValueError)):
        op.distance([1], [1, 2])
