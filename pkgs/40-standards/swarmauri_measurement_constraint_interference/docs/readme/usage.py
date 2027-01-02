from swarmauri_measurement_constraint_interference import (
    ConstraintInterferenceMeasurement,
)

provider = ConstraintInterferenceMeasurement()
print(
    provider.evaluate(
        {1: {"a": True, "b": False}},
        {1: {"a": False, "b": True}},
        protect="a",
        improve="b",
    )
)
