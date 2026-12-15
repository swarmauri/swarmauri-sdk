import pytest
from swarmauri_vector_default import Vector
from swarmauri_standard.distances.CanberraDistance import CanberraDistance
from swarmauri_standard.distances.ChebyshevDistance import ChebyshevDistance
from swarmauri_standard.distances.ChiSquaredDistance import ChiSquaredDistance
from swarmauri_standard.distances.JaccardIndexDistance import (
    JaccardIndexDistance,
)
from swarmauri_standard.distances.SorensenDiceDistance import (
    SorensenDiceDistance,
)


@pytest.mark.unit
def test_zero_contributions():
    assert CanberraDistance().distance(
        Vector(value=[0, 1]), Vector(value=[0, 2])
    ) == pytest.approx(1 / 3)
    for cls in (JaccardIndexDistance, SorensenDiceDistance):
        assert cls().distance(Vector(value=[]), Vector(value=[])) == 0
    assert (
        SorensenDiceDistance().distance(
            Vector(value=[0, 1]), Vector(value=[1, 0])
        )
        == 1
    )


@pytest.mark.unit
def test_invalid_domains():
    with pytest.raises(ValueError):
        ChebyshevDistance().distance(Vector(value=[1]), Vector(value=[1, 2]))
    with pytest.raises(ValueError):
        ChiSquaredDistance().distance(Vector(value=[-1]), Vector(value=[1]))
