from swarmauri_measurement_mann_kendall import MannKendallMeasurement

provider = MannKendallMeasurement()
print(provider.test([1, 2, 2, 4]).p_value)
