from swarmauri_semimetric_jensen_shannon import JensenShannonSemimetric

measurement = JensenShannonSemimetric()
x, y = [0.9, 0.1], [0.5, 0.5]
print(measurement.evaluate_many([x], [x, y]))
