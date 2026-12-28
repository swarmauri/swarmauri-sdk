from swarmauri_semimetric_power import PowerSemimetric

measurement = PowerSemimetric(metric=lambda a, b: abs(a - b), power=2)
x, y = 0, 2
print(measurement.evaluate_many([x], [x, y]))
