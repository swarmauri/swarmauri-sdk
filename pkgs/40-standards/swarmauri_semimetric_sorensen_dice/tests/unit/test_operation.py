import pytest
from swarmauri_semimetric_sorensen_dice import SorensenDiceSemimetric


@pytest.mark.unit
def test_domain_and_serialization():
    op = SorensenDiceSemimetric()
    a, b = {1, 2}, {2}
    assert op.evaluate(a, b) == pytest.approx(1 / 3)
    assert op.distances([a, b], [b]) == [[op.distance(a, b)], [0.0]]
    assert op.check_symmetry(a, b)
    assert op.check_identity_of_indiscernibles(a, b)
    assert op.check_non_negativity(a, b)
    assert (
        op.model_validate_json(op.model_dump_json()).type
        == "SorensenDiceSemimetric"
    )
    with pytest.raises((TypeError, ValueError)):
        op.distance([1], [1, 2])
