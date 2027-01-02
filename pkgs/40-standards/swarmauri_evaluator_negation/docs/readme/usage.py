from swarmauri_evaluator_negation import NegationEvaluator

provider = NegationEvaluator()
print(
    provider.evaluate(
        "Meals excluded. Parking included.",
        excluded="parking",
        included="meals",
    )
)
