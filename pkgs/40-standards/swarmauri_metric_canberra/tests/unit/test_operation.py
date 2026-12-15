import pytest
from swarmauri_metric_canberra import CanberraMetric


@pytest.mark.unit
def test_domain_and_serialization():
    op = CanberraMetric()
    a, b = [0, 1], [0, 3]
    assert op.evaluate(a, b) == pytest.approx(0.5)
    assert op.distances([a, b], [b]) == [[op.distance(a, b)], [0.0]]
    assert op.check_symmetry(a, b)
    assert op.check_identity_of_indiscernibles(a, b)
    assert op.check_non_negativity(a, b)
    assert (
        op.model_validate_json(op.model_dump_json()).type == "CanberraMetric"
    )
    with pytest.raises((TypeError, ValueError)):
        op.distance([1], [1, 2])
