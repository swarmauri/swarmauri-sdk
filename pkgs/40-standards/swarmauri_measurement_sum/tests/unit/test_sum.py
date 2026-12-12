import pandas as pd
import pytest

from swarmauri_measurement_sum import SumMeasurement


pytestmark = pytest.mark.unit


def test_result_and_serialization():
    measure = SumMeasurement(unit="count")
    assert measure([3, -2, 4.5]) == 5.5
    restored = SumMeasurement.model_validate_json(measure.model_dump_json())
    assert restored.id == measure.id
    assert restored.type == "SumMeasurement"
    assert restored.value == 5.5
    assert restored.unit == "count"


def test_series_skips_missing_values():
    measure = SumMeasurement()
    assert measure(pd.Series([None, *[3, -2, 4.5]])) == 5.5
    assert measure.value == 5.5


def test_new_call_replaces_previous_value():
    measure = SumMeasurement()
    measure([3, -2, 4.5])
    assert measure([0]) == 0
    assert measure.value == 0


def test_empty_list():
    measure = SumMeasurement()
    assert measure([]) == 0
