import pytest
from swamauri_metric_wasserstein.WassersteinMetric import WassersteinMetric
from swarmauri_vector_default import Vector


@pytest.mark.unit
def test_ubc_resource():
    assert WassersteinMetric().resource == "Metric"


@pytest.mark.unit
def test_ubc_type():
    assert WassersteinMetric().type == "WassersteinMetric"


@pytest.mark.unit
def test_serialization():
    distance = WassersteinMetric()
    assert (
        distance.id
        == WassersteinMetric.model_validate_json(distance.model_dump_json()).id
    )


@pytest.mark.unit
def test_distance_is_zero_for_identical_vectors():
    assert (
        WassersteinMetric().distance(
            Vector(value=[1, 2]), Vector(value=[1, 2])
        )
        == 0.0
    )


@pytest.mark.unit
def test_distance_for_shifted_vectors():
    assert (
        WassersteinMetric().distance(
            Vector(value=[0.0, 1.0, 2.0]),
            Vector(value=[1.0, 2.0, 3.0]),
        )
        == 1.0
    )


@pytest.mark.unit
def test_distance_rejects_empty_vectors():
    with pytest.raises(ValueError, match="non-empty vectors"):
        WassersteinMetric().distance(Vector(value=[]), Vector(value=[1.0]))


# Bypass Vector validation only for malformed inputs to reach the metric.
@pytest.mark.unit
def test_distance_rejects_nan_values():
    with pytest.raises(ValueError, match="does not accept NaN"):
        WassersteinMetric().distance(
            Vector.model_construct(value=[1.0, float("nan")]),
            Vector(value=[1.0]),
        )


@pytest.mark.unit
def test_distance_rejects_infinite_values():
    with pytest.raises(ValueError, match="finite values"):
        WassersteinMetric().distance(
            Vector.model_construct(value=[1.0, float("inf")]),
            Vector(value=[1.0]),
        )


@pytest.mark.unit
def test_distance_rejects_nan_values_in_second_vector():
    with pytest.raises(ValueError, match="does not accept NaN"):
        WassersteinMetric().distance(
            Vector(value=[1.0]),
            Vector.model_construct(value=[1.0, float("nan")]),
        )


@pytest.mark.unit
def test_legacy_vector_and_canonical_providers_coexist():
    from swarmauri_metric_wasserstein import EmpiricalMeasure
    from swarmauri_metric_wasserstein import WassersteinMetric as Canonical
    from swarmauri_pseudometric_wasserstein import WassersteinPseudometric

    x = Vector(value=[0.0, 2.0])
    y = Vector(value=[2.0, 0.0, 2.0, 0.0])
    expected = Canonical().distance(
        EmpiricalMeasure(x.value), EmpiricalMeasure(y.value)
    )
    assert expected == 0.0
    assert WassersteinMetric().distance(x, y) == expected
    assert WassersteinPseudometric().distance(x, y) == expected


@pytest.mark.unit
def test_pairwise_batch_preserves_legacy_row():
    op = WassersteinMetric()
    x, y = Vector(value=[1]), Vector(value=[3])
    assert op.distances(x, [x, y]) == [0, 2]
    assert op.evaluate_many([x, y], [x, y]) == [[0, 2], [2, 0]]


@pytest.mark.unit
def test_legacy_distance_preserves_adjacent_large_integers():
    x = Vector(value=[2**53 + 1])
    y = Vector(value=[float(2**53)])
    assert WassersteinMetric().distance(x, y) == 1
