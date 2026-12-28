from swarmauri_measurement_minimumlength import MinimumLengthMeasurement

measure = MinimumLengthMeasurement(unit="characters")
measure(["cat", "hello", "ox"])
saved = measure.model_dump_json()
restored = MinimumLengthMeasurement.model_validate_json(saved)
assert restored.value == 2
assert restored.unit == "characters"
