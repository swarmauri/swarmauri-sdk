from swarmauri_measurement_crossplatformconsistency import (
    CrossPlatformConsistencyMeasurement,
)


metric = CrossPlatformConsistencyMeasurement()
value = metric.evaluate([("Linux", "Windows", b"a", b"a")])
assert abs(value - (1)) < 1e-5
print(value)
