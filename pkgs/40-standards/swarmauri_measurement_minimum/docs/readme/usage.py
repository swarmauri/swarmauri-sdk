from swarmauri_measurement_minimum import MinimumMeasurement

measure = MinimumMeasurement(unit="count")
measure([3, -2, 4.5])
saved = measure.model_dump_json()
restored = MinimumMeasurement.model_validate_json(saved)
assert restored.value == -2
assert restored.unit == "count"
