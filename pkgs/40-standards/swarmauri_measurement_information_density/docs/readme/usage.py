from swarmauri_measurement_information_density import (
    InformationDensityMeasurement,
)

provider = InformationDensityMeasurement()
print(provider.calculate(2, 8))
