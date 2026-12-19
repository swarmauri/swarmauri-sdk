from swarmauri_measurement_improvement import ImprovementMeasurement

print(
    ImprovementMeasurement().evaluate(
        [{"a": True, "b": False}, {"a": False, "b": True}]
    )
)
