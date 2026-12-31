from swarmauri_measurement_crossplatformconsistency import (
    CrossPlatformConsistencyMeasurement,
)


metric = CrossPlatformConsistencyMeasurement()
value = metric.evaluate([("Linux", "Windows", b"a", b"b")])
assert abs(value - (0)) < 1e-5
print(value)
