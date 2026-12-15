from swarmauri_quasimetric_weighted_set_difference import (
    WeightedSetDifferenceQuasimetric,
)

measurement = WeightedSetDifferenceQuasimetric(addition_cost=5, removal_cost=1)
x, y = {"read"}, {"read", "write", "search"}
print(measurement.evaluate_many([x], [x, y]))
