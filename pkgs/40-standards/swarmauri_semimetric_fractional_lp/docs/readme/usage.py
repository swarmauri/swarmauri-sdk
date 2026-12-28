from swarmauri_semimetric_fractional_lp import FractionalLpSemimetric

measurement = FractionalLpSemimetric(p=0.5)
x, y = [0, 0], [1, 1]
print(measurement.evaluate_many([x], [x, y]))
