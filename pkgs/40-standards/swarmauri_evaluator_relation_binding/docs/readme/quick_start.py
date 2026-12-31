from swarmauri_evaluator_relation_binding import RelationBindingEvaluator

provider = RelationBindingEvaluator()
print(
    provider.evaluate(
        "Freight included. Customs excluded.",
        kind="coverage",
        included="freight",
        excluded="customs",
    ).passed
)
