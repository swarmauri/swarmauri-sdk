from swarmauri_measurement_preservation import PreservationMeasurement

print(
    PreservationMeasurement().evaluate(
        [{"a": True, "b": False}, {"a": False, "b": True}]
    )
)
