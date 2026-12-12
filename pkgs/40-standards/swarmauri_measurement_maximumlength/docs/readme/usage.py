from swarmauri_measurement_maximumlength import MaximumLengthMeasurement

measure = MaximumLengthMeasurement(unit="characters")
measure(["cat", "hello", "ox"])
saved = measure.model_dump_json()
restored = MaximumLengthMeasurement.model_validate_json(saved)
assert restored.value == 5
assert restored.unit == "characters"
