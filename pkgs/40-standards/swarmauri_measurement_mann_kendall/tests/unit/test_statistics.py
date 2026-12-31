import pytest
from swarmauri_measurement_mann_kendall import MannKendallMeasurement


@pytest.mark.parametrize(
    "values,s,var,p",
    [
        ([1, 2, 3, 4], 6, 26 / 3, 1 / 12),
        ([1, 1, 2], 2, 8 / 3, 2 / 3),
        ([1, 1], 0, 0, 1),
    ],
)
def test_ties(values, s, var, p):
    for xs, sign in [(values, 1), (values[::-1], -1)]:
        r = MannKendallMeasurement().test(xs)
        assert r.statistic == s * sign and r.variance == pytest.approx(var)
        assert r.p_value == pytest.approx(p)


def test_normal():
    m = MannKendallMeasurement()
    r = m.test(list(range(10)))
    assert r.method == "normal" and 0 < r.p_value < 0.001
    with pytest.raises(ValueError):
        m.test([1, float("nan")])
