import pytest
from pathlib import Path
from importlib.metadata import distribution
import runpy
from swarmauri_measurement_setoverlap import SetOverlapMeasurement


@pytest.mark.unit
def test_registration():
    dist = distribution("swarmauri_measurement_setoverlap")
    assert dist.version == "0.1.0"
    (entry,) = dist.entry_points.select(
        group="swarmauri.measurements", name="SetOverlapMeasurement"
    )
    assert entry.load() is SetOverlapMeasurement


@pytest.mark.unit
@pytest.mark.parametrize(
    "script, expected", [("quick_start", "0.5"), ("usage", "1.0")]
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
        SetOverlapMeasurement().measure(frozenset("ab"), frozenset("a")).value
        == 0.5
    )
    with pytest.raises(ValueError):
        SetOverlapMeasurement().evaluate(None, None)
