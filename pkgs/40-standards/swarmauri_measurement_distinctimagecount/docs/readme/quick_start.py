from swarmauri_measurement_distinctimagecount import (
    DistinctImageCountMeasurement,
)


metric = DistinctImageCountMeasurement()
value = metric.evaluate([b"a" * 32, b"a" * 32])
assert abs(value - (1)) < 1e-5
print(value)
