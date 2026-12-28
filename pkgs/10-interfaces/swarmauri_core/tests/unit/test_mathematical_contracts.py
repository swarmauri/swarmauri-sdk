import pytest
from swarmauri_core.axioms import CONTRACTS
from swarmauri_core.measurements.arity import IPairwiseMeasurement


@pytest.mark.unit
def test_independent_obligations():
    for code, omitted in [
        ("Q", "symmetry"),
        ("D", "triangle"),
        ("P", "separation"),
    ]:
        assert CONTRACTS[code] == CONTRACTS["M"] - {omitted}
    assert CONTRACTS["U"] == CONTRACTS["D"] & CONTRACTS["P"]
    assert IPairwiseMeasurement[int, float]
