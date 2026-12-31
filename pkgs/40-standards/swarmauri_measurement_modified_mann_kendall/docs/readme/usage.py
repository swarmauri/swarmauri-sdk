from swarmauri_measurement_modified_mann_kendall import (
    ModifiedMannKendallMeasurement,
)

provider = ModifiedMannKendallMeasurement()
print(provider.evaluate(range(10), block=2))
