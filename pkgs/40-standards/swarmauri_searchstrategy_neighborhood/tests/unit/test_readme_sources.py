import pytest
from pathlib import Path
from importlib.metadata import distribution
import runpy
from swarmauri_searchstrategy_neighborhood import NeighborhoodSearchStrategy


@pytest.mark.unit
def test_registration():
    dist = distribution("swarmauri_searchstrategy_neighborhood")
    assert dist.version == "0.1.0"
    (entry,) = dist.entry_points.select(
        group="swarmauri.search_strategies", name="NeighborhoodSearchStrategy"
    )
    assert entry.load() is NeighborhoodSearchStrategy


@pytest.mark.unit
@pytest.mark.parametrize(
    "script, expected",
    [("quick_start", "['00', '11']"), ("usage", "['ab', 'cd']")],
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
        NeighborhoodSearchStrategy().propose(["x"], seeds=["yy"])
