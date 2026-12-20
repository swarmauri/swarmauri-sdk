import pytest
from pathlib import Path
from importlib.metadata import distribution
import runpy
from swarmauri_measurement_disagreement import DisagreementMeasurement


@pytest.mark.unit
def test_registration():
    dist = distribution("swarmauri_measurement_disagreement")
    assert dist.version == "0.1.0"
    (entry,) = dist.entry_points.select(
        group="swarmauri.measurements", name="DisagreementMeasurement"
    )
    assert entry.load() is DisagreementMeasurement


@pytest.mark.unit
@pytest.mark.parametrize(
    "script, expected", [("quick_start", "0.5"), ("usage", "0.0")]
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
        DisagreementMeasurement().measure((True, False), (True, True)).value
        == 0.5
    )
    with pytest.raises(ValueError):
        DisagreementMeasurement().evaluate((), ())
