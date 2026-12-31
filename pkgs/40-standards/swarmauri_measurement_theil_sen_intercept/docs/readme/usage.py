from swarmauri_measurement_theil_sen_intercept import (
    TheilSenInterceptMeasurement,
)

provider = TheilSenInterceptMeasurement()
print(provider.evaluate([1, 2, 3], [1, 2, 3], slope=1.0))
