from swarmauri_measurement_constraint_interaction import (
    ConstraintInteractionMeasurement,
)

provider = ConstraintInteractionMeasurement()
print(
    provider.evaluate(
        {
            frozenset(): 1,
            frozenset("a"): 1,
            frozenset("b"): 1,
            frozenset("ab"): 0,
        },
        factors=("a", "b"),
    )
)
