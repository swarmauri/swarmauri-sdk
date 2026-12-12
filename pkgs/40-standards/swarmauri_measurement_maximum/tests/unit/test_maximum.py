import pandas as pd
import pytest

from swarmauri_measurement_maximum import MaximumMeasurement


pytestmark = pytest.mark.unit


def test_result_and_serialization():
    measure = MaximumMeasurement(unit="count")
    assert measure([3, -2, 4.5]) == 4.5
    restored = MaximumMeasurement.model_validate_json(
        measure.model_dump_json()
    )
    assert restored.id == measure.id
    assert restored.type == "MaximumMeasurement"
    assert restored.value == 4.5
    assert restored.unit == "count"


def test_series_skips_missing_values():
    measure = MaximumMeasurement()
    assert measure(pd.Series([None, *[3, -2, 4.5]])) == 4.5
    assert measure.value == 4.5


def test_new_call_replaces_previous_value():
    measure = MaximumMeasurement()
    measure([3, -2, 4.5])
    assert measure([0]) == 0
    assert measure.value == 0


def test_empty_list():
    measure = MaximumMeasurement()
    with pytest.raises(ValueError):
        measure([])
