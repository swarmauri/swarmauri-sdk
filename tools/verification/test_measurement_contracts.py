"""Run in an environment containing all measurement distributions."""

import pytest
from measurement_contracts import check
from swarmauri_measurement_precision import PrecisionMeasurement
from swarmauri_measurement_recall import RecallMeasurement
from swarmauri_measurement_f1 import F1Measurement
from swarmauri_measurementrecords_default import ConfusionMatrix


@pytest.mark.unit
def test_installed_signatures():
    check()


@pytest.mark.unit
@pytest.mark.parametrize(
    "provider,expected",
    [
        (PrecisionMeasurement, 0.8),
        (RecallMeasurement, 0.5),
        (F1Measurement, 8 / 13),
    ],
)
def test_interchangeable_rates(provider, expected):
    model = provider()
    assert model.measure(ConfusionMatrix(4, 1, 4)).value == pytest.approx(
        expected
    )
    assert model.measure(ConfusionMatrix(0, 0, 0)).status == "undefined"
