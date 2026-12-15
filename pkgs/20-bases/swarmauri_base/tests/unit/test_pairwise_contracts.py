from operator import eq
import pytest
from swarmauri_base.measurements.diagnostics import Diagnostics
from swarmauri_base.measurements.pairwise import cosine, lp, squared_euclidean
from swarmauri_core.axioms import supported_contracts, CONTRACTS


@pytest.mark.unit
def test_contract_implications():
    assert supported_contracts(CONTRACTS["M"]) == {"M", "D", "P", "Q", "U"}
    assert supported_contracts(CONTRACTS["P"]) == {"P", "U"}
    assert supported_contracts(CONTRACTS["D"]) == {"D", "U"}


@pytest.mark.unit
def test_squared_counterexample():
    check = Diagnostics(squared_euclidean, eq)
    assert check.check_non_negativity([0], [1])
    assert check.check_zero_diagonal([0])
    assert check.check_symmetry([0], [1])
    assert check.check_separation([0], [1])
    assert not check.check_triangle_inequality([0], [1], [2])


@pytest.mark.unit
def test_score_domain():
    check = Diagnostics(cosine, eq)
    assert check.check_unit_diagonal([1, 2])
    assert not check.check_unit_separation([1], [2])
    assert check.check_bounds([1], [-1], -1, 1)
    with pytest.raises(ValueError):
        cosine([0], [0])
    assert lp([1e200], [0], 4) == 1e200
    with pytest.raises(ValueError):
        lp([float("nan")], [0], 2)
