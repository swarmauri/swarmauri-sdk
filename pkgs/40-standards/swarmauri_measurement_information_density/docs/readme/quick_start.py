from swarmauri_measurement_information_density import (
    InformationDensityMeasurement,
)

provider = InformationDensityMeasurement()
print(provider.evaluate(2, 8))
