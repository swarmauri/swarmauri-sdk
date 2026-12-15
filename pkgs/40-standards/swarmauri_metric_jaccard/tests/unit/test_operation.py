import pytest
from swarmauri_metric_jaccard import JaccardMetric


@pytest.mark.unit
def test_domain_and_serialization():
    op = JaccardMetric()
    a, b = {1, 2}, {2, 3}
    assert op.evaluate(a, b) == pytest.approx(2 / 3)
    assert op.distances([a, b], [b]) == [[op.distance(a, b)], [0.0]]
    assert op.check_symmetry(a, b)
    assert op.check_identity_of_indiscernibles(a, b)
    assert op.check_non_negativity(a, b)
    assert op.model_validate_json(op.model_dump_json()).type == "JaccardMetric"
    with pytest.raises((TypeError, ValueError)):
        op.distance([1], [1, 2])
