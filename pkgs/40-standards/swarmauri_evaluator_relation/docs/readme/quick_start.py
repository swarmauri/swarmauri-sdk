from swarmauri_evaluator_relation import RelationEvaluator, Relation

provider = RelationEvaluator()
print(
    provider.evaluate(
        [Relation("A", "owns", "B")], required=[Relation("A", "owns", "B")]
    ).passed
)
