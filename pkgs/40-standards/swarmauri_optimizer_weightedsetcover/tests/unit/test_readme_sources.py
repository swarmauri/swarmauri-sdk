import pytest
from pathlib import Path
from importlib.metadata import distribution
import runpy
from swarmauri_optimizer_weightedsetcover import WeightedSetCoverOptimizer


@pytest.mark.unit
def test_registration():
    dist = distribution("swarmauri_optimizer_weightedsetcover")
    assert dist.version == "0.1.0"
    (entry,) = dist.entry_points.select(
        group="swarmauri.optimizers", name="WeightedSetCoverOptimizer"
    )
    assert entry.load() is WeightedSetCoverOptimizer


@pytest.mark.unit
@pytest.mark.parametrize(
    "script, expected", [("quick_start", "Y"), ("usage", "['api']")]
)
def test_examples(script, expected, capsys):
    runpy.run_path(
        str(Path(__file__).parents[2] / "docs/readme" / (script + ".py")),
        run_name="__main__",
    )
    assert capsys.readouterr().out.strip() == expected


@pytest.mark.unit
def test_contract():
    assert (
        WeightedSetCoverOptimizer().optimize(
            {"X": [1], "Y": [1, 2]}, universe=[1, 2], costs={"Y": 4}
        )["selected"][0][0]
        == "X"
    )
