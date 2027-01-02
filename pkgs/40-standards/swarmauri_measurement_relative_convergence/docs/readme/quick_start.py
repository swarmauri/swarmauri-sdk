from swarmauri_measurement_relative_convergence import (
    RelativeConvergenceMeasurement,
)

provider = RelativeConvergenceMeasurement()
print(provider.evaluate(10, 4))
