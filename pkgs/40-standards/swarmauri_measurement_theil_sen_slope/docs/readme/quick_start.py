from swarmauri_measurement_theil_sen_slope import TheilSenSlopeMeasurement

provider = TheilSenSlopeMeasurement()
print(provider.evaluate([0, 1, 3], [2, 4, 8]))
