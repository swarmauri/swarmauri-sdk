from swarmauri_measurement_directional_alignment import (
    DirectionalAlignmentMeasurement,
)

provider = DirectionalAlignmentMeasurement()
print(provider.evaluate([0, 0], [1, 0], [2, 0]))
