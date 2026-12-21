import pytest
from pathlib import Path
from importlib.metadata import distribution
import runpy
from swarmauri_measurement_regression import RegressionMeasurement


@pytest.mark.unit
def test_registration():
    dist = distribution("swarmauri_measurement_regression")
    assert dist.version == "0.1.0"
    (entry,) = dist.entry_points.select(
        group="swarmauri.measurements", name="RegressionMeasurement"
    )
    assert entry.load() is RegressionMeasurement


@pytest.mark.unit
@pytest.mark.parametrize(
    "script, expected", [("quick_start", "1.0"), ("usage", "None")]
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
        RegressionMeasurement().evaluate([{"a": True}, {"b": True}])
