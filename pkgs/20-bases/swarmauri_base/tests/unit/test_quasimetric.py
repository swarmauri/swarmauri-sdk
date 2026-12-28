from typing import Literal
import pytest
from swarmauri_core.quasimetrics import IQuasimetric
from swarmauri_core.metrics.IMetric import IMetric
from swarmauri_core.pseudometrics.IPseudometric import IPseudometric
from swarmauri_base.axioms.enums import Property
from swarmauri_core.axioms import CONTRACTS
from swarmauri_base.quasimetrics import QuasimetricBase


class DirectedLine(QuasimetricBase):
    type: Literal["DirectedLine"] = "DirectedLine"

    def distance(self, x, y):
        return max(y - x, 2 * (x - y))


@pytest.mark.unit
def test_directed_cost():
    with pytest.raises(TypeError):
        QuasimetricBase()
    op = DirectedLine()
    assert isinstance(op, IQuasimetric)
    assert (
        op.required == CONTRACTS["Q"] == IMetric.required - {Property.SYMMETRY}
    )
    assert IPseudometric.required == IMetric.required - {Property.SEPARATION}
    assert op.evaluate(0, 1) == 1
    assert op.evaluate(1, 0) == 2
    assert op.distances([0, 1], [0, 1]) == [[0, 1], [2, 0]]
    assert op.check_triangle_inequality(2, 1, 0)
    assert op.check_identity_of_indiscernibles(2, 2)
