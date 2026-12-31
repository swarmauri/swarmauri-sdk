from swarmauri_measurement_convergence_velocity import (
    ConvergenceVelocityMeasurement,
)

provider = ConvergenceVelocityMeasurement()
print(provider.evaluate(8, 4, 2))
