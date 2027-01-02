from swarmauri_evaluator_compression_efficiency import (
    CompressionEfficiencyEvaluator,
)

provider = CompressionEfficiencyEvaluator()
print(
    provider.evaluate(
        (
            1,
            0.5,
        ),
        minimum=1,
    )[1]
)
