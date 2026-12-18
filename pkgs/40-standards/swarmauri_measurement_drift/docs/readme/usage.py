from swarmauri_measurement_drift import DriftMeasurement

provider = DriftMeasurement()
print(provider(data=[("v1", "v1")]))
