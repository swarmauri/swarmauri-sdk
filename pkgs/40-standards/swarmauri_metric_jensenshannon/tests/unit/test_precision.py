import pytest
from swarmauri_metric_jensenshannon import JensenShannonMetric

from itertools import product


def test_metric():
    m = JensenShannonMetric(unit="bits")
    ps = [[i / 4, 1 - i / 4] for i in range(5)]
    assert m.distance(ps[0], ps[-1]) == 1
    for x, y, z in product(ps, repeat=3):
        assert m.evaluate(x, y) == pytest.approx(m.evaluate(y, x))
        assert (m.evaluate(x, y) == 0) == (x == y)
        assert m.evaluate(x, z) <= m.evaluate(x, y) + m.evaluate(y, z) + 1e-14
