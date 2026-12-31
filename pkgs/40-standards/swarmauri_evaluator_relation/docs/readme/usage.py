from swarmauri_evaluator_relation import RelationEvaluator, Relation

provider = RelationEvaluator()
print(provider.evaluate([], required=[Relation("A", "owns", "B")]).passed)
