import pytest
from swarmauri_metric_wasserstein import EmpiricalMeasure, WassersteinMetric


@pytest.mark.unit
def test_canonical_mass_and_separation():
    x = EmpiricalMeasure([0, 2])
    y = EmpiricalMeasure([2, 0, 2, 0])
    z = EmpiricalMeasure([0, 0, 2])
    assert x == y and hash(x) == hash(y)
    assert x != z
    metric = WassersteinMetric()
    assert metric.distances(x, [y, z]) == [0, pytest.approx(1 / 3)]
    assert metric.check_identity_of_indiscernibles(x, y)
    assert metric.check_identity_of_indiscernibles(x, z)
    assert metric.check_symmetry(x, z)
    assert metric.check_non_negativity(x, z)
    assert metric.check_triangle_inequality(x, z, EmpiricalMeasure([0]))


@pytest.mark.unit
def test_preserves_adjacent_large_integers():
    n = 2**55
    assert (
        WassersteinMetric().distance(
            EmpiricalMeasure([n]), EmpiricalMeasure([n + 1])
        )
        == 1
    )


@pytest.mark.unit
def test_metric_rejects_raw_sequences():
    with pytest.raises(TypeError, match="EmpiricalMeasure"):
        WassersteinMetric().distance([1, 2], [2, 1])


@pytest.mark.unit
@pytest.mark.parametrize("samples", [[], [float("inf")], [float("nan")]])
def test_rejects_invalid_samples(samples):
    with pytest.raises(ValueError):
        EmpiricalMeasure(samples)


@pytest.mark.unit
@pytest.mark.parametrize("samples", ["12", ["1"], [True]])
def test_rejects_non_numeric_data(samples):
    with pytest.raises(TypeError):
        EmpiricalMeasure(samples)


@pytest.mark.unit
def test_underflow_never_implies_equality():
    with pytest.raises(ArithmeticError):
        WassersteinMetric().distance(
            EmpiricalMeasure([0]), EmpiricalMeasure([0, 5e-324])
        )
