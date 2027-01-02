from swarmauri_measurement_semantic_retention import (
    SemanticRetentionMeasurement,
)

provider = SemanticRetentionMeasurement()
print(provider.calculate([1, 0.5]))
