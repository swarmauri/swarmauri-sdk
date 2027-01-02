from swarmauri_measurement_compression_efficiency import (
    CompressionEfficiencyMeasurement,
)

provider = CompressionEfficiencyMeasurement()
print(provider.calculate(1, 0.5))
