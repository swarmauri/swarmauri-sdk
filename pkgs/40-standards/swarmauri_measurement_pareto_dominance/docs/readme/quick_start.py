from swarmauri_measurement_pareto_dominance import ParetoDominanceMeasurement

provider = ParetoDominanceMeasurement()
print(provider.evaluate([1, 4], [2, 3], ["min", "max"]))
