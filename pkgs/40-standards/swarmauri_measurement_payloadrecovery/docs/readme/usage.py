from swarmauri_measurement_payloadrecovery import PayloadRecoveryMeasurement


metric = PayloadRecoveryMeasurement()
value = metric.evaluate([(b"a", b"a")])
assert abs(value - (1)) < 1e-5
print(value)
