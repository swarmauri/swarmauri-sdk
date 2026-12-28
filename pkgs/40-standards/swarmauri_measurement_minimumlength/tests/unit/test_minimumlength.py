import pandas as pd
import pytest

from swarmauri_measurement_minimumlength import MinimumLengthMeasurement


pytestmark = pytest.mark.unit


def test_result_and_serialization():
    measure = MinimumLengthMeasurement(unit="characters")
    assert measure(["cat", "hello", "ox"]) == 2
    restored = MinimumLengthMeasurement.model_validate_json(
        measure.model_dump_json()
    )
    assert restored.id == measure.id
    assert restored.type == "MinimumLengthMeasurement"
    assert restored.value == 2
    assert restored.unit == "characters"


def test_series_skips_missing_values():
    measure = MinimumLengthMeasurement()
    assert measure(pd.Series([None, *["cat", "hello", "ox"]])) == 2
    assert measure.value == 2


def test_new_call_replaces_previous_value():
    measure = MinimumLengthMeasurement()
    measure(["cat", "hello", "ox"])
    assert measure([""]) == 0
    assert measure.value == 0


def test_empty_list():
    measure = MinimumLengthMeasurement()
    with pytest.raises(ValueError):
        measure([])
