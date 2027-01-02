from swarmauri_measurement_constraint_coverage import (
    ConstraintCoverageMeasurement,
)

provider = ConstraintCoverageMeasurement()
print(provider.evaluate({"x": [("A", "B")]}, minimum=2))
