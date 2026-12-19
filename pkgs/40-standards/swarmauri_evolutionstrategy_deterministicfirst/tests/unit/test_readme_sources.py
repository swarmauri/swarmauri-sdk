import pytest
from pathlib import Path
from importlib.metadata import distribution
import runpy
from swarmauri_evolutionstrategy_deterministicfirst import (
    DeterministicFirstEvolutionStrategy,
)


@pytest.mark.unit
def test_registration():
    dist = distribution("swarmauri_evolutionstrategy_deterministicfirst")
    assert dist.version == "0.1.0"
    (entry,) = dist.entry_points.select(
        group="swarmauri.evolution_strategies",
        name="DeterministicFirstEvolutionStrategy",
    )
    assert entry.load() is DeterministicFirstEvolutionStrategy


@pytest.mark.unit
@pytest.mark.parametrize(
    "script, expected", [("quick_start", "B"), ("usage", "B")]
)
def test_examples(script, expected, capsys):
    runpy.run_path(
        str(Path(__file__).parents[2] / "docs/readme" / (script + ".py")),
        run_name="__main__",
    )
    assert capsys.readouterr().out.strip() == expected


@pytest.mark.unit
def test_contract():
    r = DeterministicFirstEvolutionStrategy().evolve(
        0,
        {"x": False},
        lambda _: {"x": True},
        limit=1,
        candidates=[1],
        propose=lambda *_: pytest.fail(),
    )
    assert not r["requested"]
