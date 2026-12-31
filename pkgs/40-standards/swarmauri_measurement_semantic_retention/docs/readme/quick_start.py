from swarmauri_measurement_semantic_retention import (
    SemanticRetentionMeasurement,
)

provider = SemanticRetentionMeasurement()
print(provider.evaluate([1, 0.5]))
