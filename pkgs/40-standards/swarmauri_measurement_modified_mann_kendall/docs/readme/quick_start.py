from swarmauri_measurement_modified_mann_kendall import (
    ModifiedMannKendallMeasurement,
)

provider = ModifiedMannKendallMeasurement()
print(provider.evaluate([4, 3, 2, 1], block=2).p_value)
