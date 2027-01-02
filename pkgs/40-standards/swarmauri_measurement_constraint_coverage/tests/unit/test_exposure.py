import pytest
from swarmauri_measurement_constraint_coverage import (
    ConstraintCoverageMeasurement,
)

pytestmark = pytest.mark.unit


def test_effective_coverage():
    m = ConstraintCoverageMeasurement()
    data = {
        "a": [("A", "B"), ("C", "D")],
        "b": [("A", "A"), ("B", "C")],
        "c": [],
        "d": [("A", "A")],
    }
    assert m.evaluate(data) == 0.5
    assert m.evaluate(data, minimum=2) == 0.25


@pytest.mark.parametrize("data", [{}, {"a": ["AB"]}, {"a": [("x", None)]}])
def test_invalid(data):
    with pytest.raises(ValueError):
        ConstraintCoverageMeasurement().evaluate(data)
