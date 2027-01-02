from swarmauri_evaluator_syntactic_compression import (
    SyntacticCompressionEvaluator,
)

provider = SyntacticCompressionEvaluator()
print(provider.evaluate(5, articles=[0], before=2, equivalent=True).efficiency)
