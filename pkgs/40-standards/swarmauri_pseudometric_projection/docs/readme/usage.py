from swarmauri_pseudometric_projection import ProjectionPseudometric

measurement = ProjectionPseudometric(matrix=[[1, 0]])
x, y = [1, 2], [4, 9]
print(measurement.evaluate_many([x], [x, y]))
