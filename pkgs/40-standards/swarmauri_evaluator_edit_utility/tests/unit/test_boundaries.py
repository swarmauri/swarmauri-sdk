import pytest
from swarmauri_evaluator_edit_utility import EditUtilityEvaluator


@pytest.mark.unit
def test_boundaries():
    ev = EditUtilityEvaluator()
    assert ev.evaluate(
        (5, 5),
        equivalent=True,
        adherent=True,
        density=(1, 1),
        needs_edit=False,
    )
    for eq, ad, d in [(False, True, 2), (True, False, 2), (True, True, 0.5)]:
        assert not ev.evaluate(
            (5, 4), equivalent=eq, adherent=ad, density=(1, d)
        )
    with pytest.raises(ValueError):
        ev.evaluate((0, 2), equivalent=True, adherent=True, density=(1, 1))
