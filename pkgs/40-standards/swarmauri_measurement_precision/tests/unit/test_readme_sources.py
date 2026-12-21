import pytest
from pathlib import Path
from importlib.metadata import distribution
import runpy
from swarmauri_measurement_precision import PrecisionMeasurement


@pytest.mark.unit
def test_registration():
    dist = distribution("swarmauri_measurement_precision")
    assert dist.version == "0.1.0"
    (entry,) = dist.entry_points.select(
        group="swarmauri.measurements", name="PrecisionMeasurement"
    )
    assert entry.load() is PrecisionMeasurement


@pytest.mark.unit
@pytest.mark.parametrize(
    "script, expected", [("quick_start", "0.75"), ("usage", "None")]
)
def test_examples(script, expected, capsys):
    runpy.run_path(
        str(Path(__file__).parents[2] / "docs/readme" / (script + ".py")),
        run_name="__main__",
    )
    assert capsys.readouterr().out.strip() == expected


@pytest.mark.unit
def test_contract():
    from swarmauri_base.measurements.classification import ConfusionMatrix

    assert PrecisionMeasurement().evaluate(ConfusionMatrix(2, 0, 0)) == 1
