from swarmauri_measurement_constraint_interaction import (
    ConstraintInteractionMeasurement,
)

provider = ConstraintInteractionMeasurement()
print(
    provider.evaluate(
        {
            frozenset(): 0,
            frozenset("a"): 1,
            frozenset("b"): 1,
            frozenset("ab"): 3,
        },
        factors=("a", "b"),
    )
)
