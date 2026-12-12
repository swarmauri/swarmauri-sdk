from swarmauri_measurement_maximum import MaximumMeasurement

measure = MaximumMeasurement(unit="count")
measure([3, -2, 4.5])
saved = measure.model_dump_json()
restored = MaximumMeasurement.model_validate_json(saved)
assert restored.value == 4.5
assert restored.unit == "count"
