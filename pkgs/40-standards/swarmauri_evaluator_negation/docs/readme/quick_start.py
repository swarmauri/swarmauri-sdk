from swarmauri_evaluator_negation import NegationEvaluator

provider = NegationEvaluator()
print(
    provider.evaluate(
        "Parking excluded. Meals included.",
        excluded="parking",
        included="meals",
    )
)
