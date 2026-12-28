import pandas as pd
import pytest

from swarmauri_measurement_maximumlength import MaximumLengthMeasurement


pytestmark = pytest.mark.unit


def test_result_and_serialization():
    measure = MaximumLengthMeasurement(unit="characters")
    assert measure(["cat", "hello", "ox"]) == 5
    restored = MaximumLengthMeasurement.model_validate_json(
        measure.model_dump_json()
    )
    assert restored.id == measure.id
    assert restored.type == "MaximumLengthMeasurement"
    assert restored.value == 5
    assert restored.unit == "characters"


def test_series_skips_missing_values():
    measure = MaximumLengthMeasurement()
    assert measure(pd.Series([None, *["cat", "hello", "ox"]])) == 5
    assert measure.value == 5


def test_new_call_replaces_previous_value():
    measure = MaximumLengthMeasurement()
    measure(["cat", "hello", "ox"])
    assert measure([""]) == 0
    assert measure.value == 0


def test_empty_list():
    measure = MaximumLengthMeasurement()
    with pytest.raises(ValueError):
        measure([])
