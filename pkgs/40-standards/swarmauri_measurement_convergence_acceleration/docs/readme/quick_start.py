from swarmauri_measurement_convergence_acceleration import (
    ConvergenceAccelerationMeasurement,
)

provider = ConvergenceAccelerationMeasurement()
print(provider.evaluate(1, 5, 2))
