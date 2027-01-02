from swarmauri_measurement_pareto_hypervolume import (
    ParetoHypervolumeMeasurement,
)

provider = ParetoHypervolumeMeasurement()
print(provider.evaluate([(1, 2), (2, 1)], reference=(0, 0)))
