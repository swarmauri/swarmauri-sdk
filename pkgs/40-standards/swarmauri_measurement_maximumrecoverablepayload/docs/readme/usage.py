from swarmauri_measurement_maximumrecoverablepayload import (
    MaximumRecoverablePayloadMeasurement,
)


metric = MaximumRecoverablePayloadMeasurement()
value = metric.evaluate([(8, False)])
assert abs(value - (0)) < 1e-5
print(value)
