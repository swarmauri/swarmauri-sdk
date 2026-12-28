from swarmauri_quasimetric_asymmetric_hamming import (
    AsymmetricHammingQuasimetric,
)

measurement = AsymmetricHammingQuasimetric(set_cost=5, clear_cost=1)
x, y = [0, 1, 0], [1, 0, 1]
print(measurement.evaluate_many([x], [x, y]))
