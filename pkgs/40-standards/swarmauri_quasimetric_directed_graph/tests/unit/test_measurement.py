import pytest
from swarmauri_quasimetric_directed_graph import DirectedGraphQuasimetric


@pytest.mark.unit
def test_measurement():
    measurement = DirectedGraphQuasimetric(
        edges=[
            ("draft", "review", 2),
            ("review", "live", 3),
            ("live", "draft", 10),
        ]
    )
    x, y = "draft", "live"
    assert measurement.evaluate(x, x) == pytest.approx(0)
    assert measurement.evaluate(x, y) == pytest.approx(5)
    assert measurement.evaluate_many([x], [x, y])[0] == pytest.approx([0, 5])
    assert measurement.evaluate(y, x) == 10
    assert measurement.check_triangle_inequality(x, "review", y)
    with pytest.raises(ValueError):
        DirectedGraphQuasimetric(edges=[("a", "b", 1)])
