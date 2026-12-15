import pytest
from swarmauri_semimetric_chi_squared import ChiSquaredSemimetric


@pytest.mark.unit
def test_domain_and_serialization():
    op = ChiSquaredSemimetric()
    a, b = [1], [3]
    assert op.evaluate(a, b) == pytest.approx(0.5)
    assert op.distances([a, b], [b]) == [[op.distance(a, b)], [0.0]]
    assert op.check_symmetry(a, b)
    assert op.check_identity_of_indiscernibles(a, b)
    assert op.check_non_negativity(a, b)
    assert (
        op.model_validate_json(op.model_dump_json()).type
        == "ChiSquaredSemimetric"
    )
    with pytest.raises((TypeError, ValueError)):
        op.distance([1], [1, 2])
