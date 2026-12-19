import pytest
from pathlib import Path
from importlib.metadata import distribution
import runpy
from swarmauri_evolutionstrategy_convergencefirst import (
    ConvergenceFirstEvolutionStrategy,
)


@pytest.mark.unit
def test_registration():
    dist = distribution("swarmauri_evolutionstrategy_convergencefirst")
    assert dist.version == "0.1.0"
    (entry,) = dist.entry_points.select(
        group="swarmauri.evolution_strategies",
        name="ConvergenceFirstEvolutionStrategy",
    )
    assert entry.load() is ConvergenceFirstEvolutionStrategy


@pytest.mark.unit
@pytest.mark.parametrize(
    "script, expected", [("quick_start", "B"), ("usage", "A")]
)
def test_examples(script, expected, capsys):
    runpy.run_path(
        str(Path(__file__).parents[2] / "docs/readme" / (script + ".py")),
        run_name="__main__",
    )
    assert capsys.readouterr().out.strip() == expected


@pytest.mark.unit
def test_contract():
    r = ConvergenceFirstEvolutionStrategy().evolve(
        0,
        {"a": None},
        None,
        history=[],
        limit=1,
        propose=lambda *_: pytest.fail(),
    )
    assert r["report"]["route"] == "inspect"
