from swarmauri_semimetric_bray_curtis import BrayCurtisSemimetric

measurement = BrayCurtisSemimetric()
x, y = [1, 2], [2, 1]
print(measurement.distances([x], [x, y]))
