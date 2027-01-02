from swarmauri_measurement_paired_bootstrap import PairedBootstrapMeasurement

provider = PairedBootstrapMeasurement()
print(provider.evaluate({"a": (2, 3), "b": (1, 3)}, seed=5).high)
