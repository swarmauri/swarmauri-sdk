import pytest
from pathlib import Path
from importlib.metadata import distribution
import runpy
from swarmauri_distribution_bernoulli import BernoulliDistribution


@pytest.mark.unit
def test_registration():
    dist = distribution("swarmauri_distribution_bernoulli")
    assert dist.version == "0.1.0"
    (entry,) = dist.entry_points.select(
        group="swarmauri.distributions", name="BernoulliDistribution"
    )
    assert entry.load() is BernoulliDistribution


@pytest.mark.unit
@pytest.mark.parametrize(
    "script, expected", [("quick_start", "0.25"), ("usage", "0.75")]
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
        BernoulliDistribution(p=1.1)
