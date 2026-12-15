from swarmauri_semimetric_squared_hellinger import SquaredHellingerSemimetric

measurement = SquaredHellingerSemimetric()
x, y = [0.9, 0.1], [0.5, 0.5]
print(measurement.evaluate_many([x], [x, y]))
