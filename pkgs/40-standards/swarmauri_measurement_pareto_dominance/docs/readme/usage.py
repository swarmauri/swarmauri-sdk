from swarmauri_measurement_pareto_dominance import ParetoDominanceMeasurement

provider = ParetoDominanceMeasurement()
print(provider.calculate([1, 3], [2, 4], ["min", "max"]))
