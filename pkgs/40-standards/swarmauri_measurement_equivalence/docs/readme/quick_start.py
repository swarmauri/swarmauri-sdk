from swarmauri_measurement_equivalence import EquivalenceMeasurement

provider = EquivalenceMeasurement()
print(provider.evaluate((-0.01, 0.02), margin=0.03))
