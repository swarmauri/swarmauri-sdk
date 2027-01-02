from swarmauri_measurement_incorrectpayloadrate import (
    IncorrectPayloadRateMeasurement,
)


metric = IncorrectPayloadRateMeasurement()
value = metric.evaluate([(b"a", b"a")])
assert abs(value - (0)) < 1e-5
print(value)
