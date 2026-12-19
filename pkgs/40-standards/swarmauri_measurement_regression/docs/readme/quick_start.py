from swarmauri_measurement_regression import RegressionMeasurement

print(
    RegressionMeasurement().evaluate(
        [{"a": True, "b": False}, {"a": False, "b": True}]
    )
)
