from swarmauri_pseudometric_weighted_lp import WeightedLpPseudometric

measurement = WeightedLpPseudometric(weights=[1, 4, 0])
x, y = [0, 0, 0], [3, 2, 9]
print(measurement.evaluate_many([x], [x, y]))
