from operator import eq
import pytest
from swarmauri_base.measurements.diagnostics import Diagnostics
from swarmauri_base.measurements.pairwise import (
    canberra,
    chi_squared,
    cosine,
    lp,
    squared_euclidean,
    supremum,
)
from swarmauri_base.axioms import supported_contracts
from swarmauri_core.axioms import CONTRACTS, IDivergence


@pytest.mark.unit
def test_contract_implications():
    assert supported_contracts(CONTRACTS["M"]) == {
        "M",
        "D",
        "P",
        "Q",
        "U",
        "divergence",
        "quasipseudometric",
        "dissimilarity",
    }
    assert supported_contracts(CONTRACTS["P"]) == {
        "P",
        "U",
        "quasipseudometric",
        "dissimilarity",
    }
    assert supported_contracts(CONTRACTS["D"]) == {
        "D",
        "U",
        "divergence",
        "dissimilarity",
    }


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


@pytest.mark.unit
@pytest.mark.parametrize("n", [2**53, 2**63, 2**100])
def test_difference_precedes_scaling(n):
    a, b = [float(n), n], [n + 3, n + 4]
    assert lp(a, b, 1) == 7
    assert lp(a, b, 2) == 5
    assert supremum(a, b) == 4
    assert squared_euclidean(a, b) == 25
    assert canberra(a, b) == pytest.approx(
        3 / (2 * n + 3) + 4 / (2 * n + 4), rel=1e-14, abs=0
    )
    assert chi_squared(a, b) == pytest.approx(
        (9 / (2 * n + 3) + 16 / (2 * n + 4)) / 2, rel=1e-14, abs=0
    )


@pytest.mark.unit
def test_scaled_terms_avoid_intermediate_overflow():
    assert canberra([-1e308, 0], [1e308, 0]) == 1
    assert chi_squared([1e308, 0], [9e307, 0]) == pytest.approx(1e306 / 3.8)
    with pytest.raises(ValueError):
        chi_squared([-1], [0])
    with pytest.raises(ValueError):
        canberra([float("inf")], [1])


@pytest.mark.unit
def test_directed_contract():
    assert supported_contracts(IDivergence.required) == {
        "dissimilarity",
        "divergence",
    }
