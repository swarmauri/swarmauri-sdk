from swarmauri_quasimetric_asymmetric_l1 import AsymmetricL1Quasimetric

measurement = AsymmetricL1Quasimetric(increase_cost=5, decrease_cost=1)
x, y = [2], [8]
print(measurement.evaluate_many([x], [x, y]))
