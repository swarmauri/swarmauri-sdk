import pytest
from pathlib import Path
from importlib.metadata import distribution
import runpy
from swarmauri_measurement_observationagreement import (
    ObservationAgreementMeasurement,
)


@pytest.mark.unit
def test_registration():
    dist = distribution("swarmauri_measurement_observationagreement")
    assert dist.version == "0.1.0"
    (entry,) = dist.entry_points.select(
        group="swarmauri.measurements", name="ObservationAgreementMeasurement"
    )
    assert entry.load() is ObservationAgreementMeasurement


@pytest.mark.unit
@pytest.mark.parametrize(
    "script, expected", [("quick_start", "None"), ("usage", "0.0")]
)
def test_examples(script, expected, capsys):
    runpy.run_path(
        str(Path(__file__).parents[2] / "docs/readme" / (script + ".py")),
        run_name="__main__",
    )
    assert capsys.readouterr().out.strip() == expected


@pytest.mark.unit
def test_contract():
    from swarmauri_measurementrecords_default import Observation

    assert (
        ObservationAgreementMeasurement()
        .measure(Observation(True, None))
        .value
        is None
    )
    with pytest.raises(ValueError):
        ObservationAgreementMeasurement().evaluate(None)
