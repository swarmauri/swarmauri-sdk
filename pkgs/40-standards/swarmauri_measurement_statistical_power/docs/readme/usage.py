from swarmauri_measurement_statistical_power import StatisticalPowerMeasurement

provider = StatisticalPowerMeasurement()
print(provider.evaluate([True, False, True, True]))
