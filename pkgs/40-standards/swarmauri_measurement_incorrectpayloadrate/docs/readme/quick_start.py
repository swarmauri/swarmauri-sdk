from swarmauri_measurement_incorrectpayloadrate import (
    IncorrectPayloadRateMeasurement,
)


metric = IncorrectPayloadRateMeasurement()
value = metric.evaluate([(b"a", b"a"), (b"b", None), (b"c", b"d")])
assert abs(value - (0.3333333333333333)) < 1e-5
print(value)
