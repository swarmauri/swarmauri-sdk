from swarmauri_measurement_constraint_interference import (
    ConstraintInterferenceMeasurement,
)

provider = ConstraintInterferenceMeasurement()
print(provider.evaluate({1: {"a": True}}, {1: {"a": False}}, protect="a"))
