from swarmauri_measurement_directional_alignment import (
    DirectionalAlignmentMeasurement,
)

provider = DirectionalAlignmentMeasurement()
print(provider.calculate([0, 0], [0, 1], [1, 0]))
