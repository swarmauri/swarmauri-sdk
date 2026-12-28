import pytest
from pathlib import Path
from importlib.metadata import distribution
import runpy
from swarmauri_measurement_variation import VariationMeasurement


@pytest.mark.unit
def test_registration():
    dist = distribution("swarmauri_measurement_variation")
    assert dist.version == "0.1.0"
    (entry,) = dist.entry_points.select(
        group="swarmauri.measurements", name="VariationMeasurement"
    )
    assert entry.load() is VariationMeasurement


@pytest.mark.unit
@pytest.mark.parametrize(
    "script, expected", [("quick_start", "1.0"), ("usage", "0.0")]
)
def test_examples(script, expected, capsys):
    runpy.run_path(
        str(Path(__file__).parents[2] / "docs/readme" / (script + ".py")),
        run_name="__main__",
    )
    assert capsys.readouterr().out.strip() == expected


@pytest.mark.unit
def test_contract():
    assert VariationMeasurement().measure((1.0, 0.0), (0.0, 1.0)).value == 1.0
    with pytest.raises(ValueError):
        VariationMeasurement().evaluate((0.0,), (0.0,))
