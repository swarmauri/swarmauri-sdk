from swarmauri_measurement_compression_efficiency import (
    CompressionEfficiencyMeasurement,
)

provider = CompressionEfficiencyMeasurement()
print(provider.evaluate(1, 0.5))
