from swarmauri_measurement_sum import SumMeasurement

measure = SumMeasurement(unit="count")
measure([3, -2, 4.5])
saved = measure.model_dump_json()
restored = SumMeasurement.model_validate_json(saved)
assert restored.value == 5.5
assert restored.unit == "count"
