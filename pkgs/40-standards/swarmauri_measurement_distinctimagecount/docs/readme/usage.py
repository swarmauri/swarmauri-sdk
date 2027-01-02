from swarmauri_measurement_distinctimagecount import (
    DistinctImageCountMeasurement,
)


metric = DistinctImageCountMeasurement()
value = metric.evaluate(b"a" * 32 + b"b" * 32)
assert abs(value - (2)) < 1e-5
print(value)
