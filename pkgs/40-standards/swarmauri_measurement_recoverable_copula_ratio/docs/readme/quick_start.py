from swarmauri_measurement_recoverable_copula_ratio import (
    RecoverableCopulaRatioMeasurement,
)

provider = RecoverableCopulaRatioMeasurement()
print(provider.evaluate([0], 4))
