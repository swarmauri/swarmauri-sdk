import pytest
from pathlib import Path
from importlib.metadata import distribution
import runpy
from swarmauri_distribution_categorical import CategoricalDistribution


@pytest.mark.unit
def test_registration():
    dist = distribution("swarmauri_distribution_categorical")
    assert dist.version == "0.1.0"
    (entry,) = dist.entry_points.select(
        group="swarmauri.distributions", name="CategoricalDistribution"
    )
    assert entry.load() is CategoricalDistribution


@pytest.mark.unit
@pytest.mark.parametrize(
    "script, expected", [("quick_start", "0.7"), ("usage", "0.0")]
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
        CategoricalDistribution(labels=["a", "a"], weights=[0.5, 0.5])
