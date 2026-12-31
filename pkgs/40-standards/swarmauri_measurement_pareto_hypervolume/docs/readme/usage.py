from swarmauri_measurement_pareto_hypervolume import (
    ParetoHypervolumeMeasurement,
)

provider = ParetoHypervolumeMeasurement()
print(provider.evaluate([(3, 4)], reference=(1, 1)))
