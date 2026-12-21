import pytest
from pathlib import Path
from importlib.metadata import distribution
import runpy
from swarmauri_metric_jensenshannon import JensenShannonMetric


@pytest.mark.unit
def test_registration():
    dist = distribution("swarmauri_metric_jensenshannon")
    assert dist.version == "0.1.0"
    (entry,) = dist.entry_points.select(
        group="swarmauri.metrics", name="JensenShannonMetric"
    )
    assert entry.load() is JensenShannonMetric


@pytest.mark.unit
@pytest.mark.parametrize(
    "script, expected", [("quick_start", "0.8326"), ("usage", "0.0")]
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
        JensenShannonMetric().evaluate([1], [0, 1])
