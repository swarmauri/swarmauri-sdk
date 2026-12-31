from swarmauri_evaluator_quantity import QuantityEvaluator

provider = QuantityEvaluator()
print(
    provider.evaluate(
        "At least 31 cases", value=31, unit="cases", relation="min"
    )
)
