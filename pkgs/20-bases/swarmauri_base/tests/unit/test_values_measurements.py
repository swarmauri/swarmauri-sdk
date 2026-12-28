"""Check typed measurement results with the same core contract."""

import pytest
from swarmauri_base.measurements import MeasurementResult
from swarmauri_core.measurements.types import IMeasurementResult


@pytest.mark.unit
def test_generic_result():
    item = MeasurementResult[int](2, "events", "count")
    assert isinstance(item, IMeasurementResult)
    assert item.status == "defined"
    assert MeasurementResult[int](**item.to_payload()) == item
    with pytest.raises(ValueError):
        MeasurementResult[int]("2", "events", "count")
    assert (
        MeasurementResult[float | None](None, "ratio", "precision").status
        == "undefined"
    )
