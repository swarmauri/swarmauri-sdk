import pytest
from pathlib import Path
from importlib.metadata import distribution
import runpy
from swarmauri_evolutionstrategy_monotonic import MonotonicEvolutionStrategy


@pytest.mark.unit
def test_registration():
    dist = distribution("swarmauri_evolutionstrategy_monotonic")
    assert dist.version == "0.1.0"
    (entry,) = dist.entry_points.select(
        group="swarmauri.evolution_strategies",
        name="MonotonicEvolutionStrategy",
    )
    assert entry.load() is MonotonicEvolutionStrategy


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
    r = MonotonicEvolutionStrategy().evolve(
        "a",
        {"x": True, "y": False},
        lambda _: {"x": False, "y": True},
        limit=1,
        candidates=["b"],
    )
    assert r["selected"] == "a"
