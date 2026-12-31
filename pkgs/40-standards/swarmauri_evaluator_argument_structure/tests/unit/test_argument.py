import pytest
from swarmauri_evaluator_argument_structure import ArgumentStructureEvaluator

pytestmark = pytest.mark.unit


@pytest.mark.parametrize(
    "s,ok",
    [
        ("Lee gave the map to Bo.", True),
        ("Lee gave Bo the map.", True),
        ("Map was given to Bo by Lee.", True),
        ("Bo was given the map by Lee.", True),
        ("Lee must give map to Bo.", True),
        ("Bo gave Lee the map.", False),
        ("Lee gave keys to Bo. Map missing.", False),
        ("Lee gave map to Bo. Bo gave map to Lee.", False),
    ],
)
def test_direction(s, ok):
    result = ArgumentStructureEvaluator().evaluate(
        s, actor="Lee", recipient="Bo", theme="map", action="give"
    )
    assert result.passed == ok
