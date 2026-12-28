import pytest
from pathlib import Path
from importlib.metadata import distribution
import runpy
from swarmauri_searchstrategy_exhaustive import ExhaustiveSearchStrategy


@pytest.mark.unit
def test_registration():
    dist = distribution("swarmauri_searchstrategy_exhaustive")
    assert dist.version == "0.1.0"
    (entry,) = dist.entry_points.select(
        group="swarmauri.search_strategies", name="ExhaustiveSearchStrategy"
    )
    assert entry.load() is ExhaustiveSearchStrategy


@pytest.mark.unit
@pytest.mark.parametrize(
    "script, expected", [("quick_start", "[1, 2]"), ("usage", "[]")]
)
def test_examples(script, expected, capsys):
    runpy.run_path(
        str(Path(__file__).parents[2] / "docs/readme" / (script + ".py")),
        run_name="__main__",
    )
    assert capsys.readouterr().out.strip() == expected


@pytest.mark.unit
def test_contract():
    assert list(ExhaustiveSearchStrategy().propose("aba")) == ["a", "b"]
