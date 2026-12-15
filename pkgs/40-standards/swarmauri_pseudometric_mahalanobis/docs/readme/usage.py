from swarmauri_pseudometric_mahalanobis import MahalanobisPseudometric

measurement = MahalanobisPseudometric(matrix=[[1, 0], [0, 0]])
x, y = [1, 2], [4, 9]
print(measurement.distances([x], [x, y]))
