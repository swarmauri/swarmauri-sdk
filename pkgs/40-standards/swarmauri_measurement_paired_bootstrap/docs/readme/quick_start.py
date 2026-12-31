from swarmauri_measurement_paired_bootstrap import PairedBootstrapMeasurement

provider = PairedBootstrapMeasurement()
print(provider.evaluate({"a": (2, 3), "b": (3, 4)}).estimate)
