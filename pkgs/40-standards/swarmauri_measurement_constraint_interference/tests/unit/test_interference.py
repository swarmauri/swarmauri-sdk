import pytest
from swarmauri_measurement_constraint_interference import (
    ConstraintInterferenceMeasurement,
)

pytestmark = pytest.mark.unit


def test_matched_losses():
    m = ConstraintInterferenceMeasurement()
    a = {
        1: dict(date=True, role=False),
        2: dict(date=True, role=True),
        3: dict(date=False, role=True),
    }
    b = {
        3: dict(date=True, role=True),
        1: dict(date=False, role=True),
        2: dict(date=False, role=True),
    }
    assert m.evaluate(a, b, protect="date", improve="role") == pytest.approx(
        1 / 3
    )
    assert m.evaluate(a, b, protect="date") == pytest.approx(2 / 3)
    assert m.evaluate(b, a, protect="date") == pytest.approx(1 / 3)


@pytest.mark.parametrize(
    "other", [{}, {2: {"x": True}}, {1: {"x": 1}}, {1: {}}]
)
def test_invalid(other):
    with pytest.raises(ValueError):
        ConstraintInterferenceMeasurement().evaluate(
            {1: {"x": True}}, other, protect="x"
        )
