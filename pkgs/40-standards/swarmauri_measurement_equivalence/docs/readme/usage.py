from swarmauri_measurement_equivalence import EquivalenceMeasurement

provider = EquivalenceMeasurement()
print(provider.evaluate((-0.1, 0.2), margin=0.1))
