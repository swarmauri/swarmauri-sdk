import pytest
from pathlib import Path
from importlib.metadata import distribution
import runpy
from swarmauri_optimizer_experimentwave import ExperimentWaveOptimizer


@pytest.mark.unit
def test_registration():
    dist = distribution("swarmauri_optimizer_experimentwave")
    assert dist.version == "0.1.0"
    (entry,) = dist.entry_points.select(
        group="swarmauri.optimizers", name="ExperimentWaveOptimizer"
    )
    assert entry.load() is ExperimentWaveOptimizer


@pytest.mark.unit
@pytest.mark.parametrize(
    "script, expected", [("quick_start", "4"), ("usage", "()")]
)
def test_examples(script, expected, capsys):
    runpy.run_path(
        str(Path(__file__).parents[2] / "docs/readme" / (script + ".py")),
        run_name="__main__",
    )
    assert capsys.readouterr().out.strip() == expected


@pytest.mark.unit
def test_contract():
    c = {
        "a": {"gains": [1], "writes": ["x"]},
        "b": {"gains": [2], "reads": ["x"]},
        "c": {"gains": [2]},
    }
    r = ExperimentWaveOptimizer().optimize(c, values={1: 3, 2: 2}, workers=3)
    assert r["selected"] == ("a", "c")
    assert r["net"] == 5
