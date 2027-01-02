from swarmauri_measurement_relative_convergence import (
    RelativeConvergenceMeasurement,
)

provider = RelativeConvergenceMeasurement()
print(provider.calculate(10, 12))
