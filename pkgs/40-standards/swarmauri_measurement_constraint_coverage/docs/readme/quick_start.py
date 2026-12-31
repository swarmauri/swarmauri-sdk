from swarmauri_measurement_constraint_coverage import (
    ConstraintCoverageMeasurement,
)

provider = ConstraintCoverageMeasurement()
print(provider.evaluate({"x": [("A", "B")], "y": []}))
