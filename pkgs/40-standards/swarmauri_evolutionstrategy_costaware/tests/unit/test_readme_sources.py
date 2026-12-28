import pytest
from pathlib import Path
from importlib.metadata import distribution
import runpy
from swarmauri_evolutionstrategy_costaware import CostAwareEvolutionStrategy


@pytest.mark.unit
def test_registration():
    dist = distribution("swarmauri_evolutionstrategy_costaware")
    assert dist.version == "0.1.0"
    (entry,) = dist.entry_points.select(
        group="swarmauri.evolution_strategies",
        name="CostAwareEvolutionStrategy",
    )
    assert entry.load() is CostAwareEvolutionStrategy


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
    with pytest.raises(ValueError):
        CostAwareEvolutionStrategy().evolve(
            0,
            {},
            None,
            candidates=[],
            limit=1,
            check_seconds=0,
            wave_seconds=1,
        )
