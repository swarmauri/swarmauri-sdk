from swarmauri_quasimetric_asymmetric_edit import AsymmetricEditQuasimetric

measurement = AsymmetricEditQuasimetric(insertion_cost=5, deletion_cost=1)
x, y = "a", "abc"
print(measurement.distances([x], [x, y]))
