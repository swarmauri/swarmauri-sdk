from swarmauri_measurement_theil_sen_intercept import (
    TheilSenInterceptMeasurement,
)

provider = TheilSenInterceptMeasurement()
print(provider.evaluate([0, 1, 3], [2, 4, 8]))
