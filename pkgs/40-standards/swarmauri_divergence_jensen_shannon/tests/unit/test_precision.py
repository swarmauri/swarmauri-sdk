import pytest
from swarmauri_divergence_jensen_shannon import JensenShannonDivergence

from math import log


def test_units_and_cancellation():
    d = JensenShannonDivergence(unit="bits").evaluate
    a, b, c = [1, 0], [0.5, 0.5], [0, 1]
    assert d(a, a) == 0 and d(a, c) == 1
    assert d(a, b) == d(b, a)
    assert d(a, c) > d(a, b) + d(b, c)
    assert JensenShannonDivergence(unit="nats").evaluate(
        a, c
    ) == pytest.approx(log(2))
    assert d(b, [0.5 + 1e-12, 0.5 - 1e-12]) == pytest.approx(
        7.213e-25, abs=0, rel=0.001
    )


@pytest.mark.parametrize("x", [[1], [-1, 2], [0.4, 0.4], [float("nan"), 0]])
def test_support(x):
    with pytest.raises(ValueError):
        JensenShannonDivergence(unit="bits").evaluate(x, [1, 0])
