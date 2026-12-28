import pandas as pd
import pytest

from swarmauri_measurement_minimum import MinimumMeasurement


pytestmark = pytest.mark.unit


def test_result_and_serialization():
    measure = MinimumMeasurement(unit="count")
    assert measure([3, -2, 4.5]) == -2
    restored = MinimumMeasurement.model_validate_json(
        measure.model_dump_json()
    )
    assert restored.id == measure.id
    assert restored.type == "MinimumMeasurement"
    assert restored.value == -2
    assert restored.unit == "count"


def test_series_skips_missing_values():
    measure = MinimumMeasurement()
    assert measure(pd.Series([None, *[3, -2, 4.5]])) == -2
    assert measure.value == -2


def test_new_call_replaces_previous_value():
    measure = MinimumMeasurement()
    measure([3, -2, 4.5])
    assert measure([0]) == 0
    assert measure.value == 0


def test_empty_list():
    measure = MinimumMeasurement()
    with pytest.raises(ValueError):
        measure([])
