import pytest
from swarmauri_pseudometric_wasserstein import WassersteinPseudometric


@pytest.mark.unit
def test_distinct_inputs_may_have_zero_distance():
    p = WassersteinPseudometric()
    x, y = [-1, 4], [4, -1, 4, -1]
    assert x != y
    assert p.distance(x, y) == 0
    assert p.similarity(x, y) == 1
    assert p.check_weak_identity(x, y)
    assert p.check_non_negativity(x, y)
    assert p.check_symmetry(x, y)
    assert p.check_triangle_inequality(x, [0], y)


@pytest.mark.unit
def test_translation_ties_and_batches():
    p = WassersteinPseudometric()
    x = [2, 0]
    ys = [[3, 1], [0, 0, 2], [0, 2]]
    assert p.distances(x, ys) == pytest.approx([1, 1 / 3, 0])
    assert p.similarities(x, ys) == pytest.approx([0.5, 0.75, 1])
    assert x == [2, 0]


@pytest.mark.unit
def test_empty_sample_is_undefined():
    with pytest.raises(ValueError):
        WassersteinPseudometric().distance([1], [])
