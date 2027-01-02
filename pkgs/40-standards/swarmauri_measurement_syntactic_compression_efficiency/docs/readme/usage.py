from swarmauri_measurement_syntactic_compression_efficiency import (
    SyntacticCompressionEfficiencyMeasurement,
)

provider = SyntacticCompressionEfficiencyMeasurement()
print(provider.evaluate(4, 1, equivalent=True))
