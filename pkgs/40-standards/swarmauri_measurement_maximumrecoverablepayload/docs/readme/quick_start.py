from swarmauri_measurement_maximumrecoverablepayload import (
    MaximumRecoverablePayloadMeasurement,
)


metric = MaximumRecoverablePayloadMeasurement()
value = metric.evaluate([(8, True), (16, False)])
assert abs(value - (8)) < 1e-5
print(value)
