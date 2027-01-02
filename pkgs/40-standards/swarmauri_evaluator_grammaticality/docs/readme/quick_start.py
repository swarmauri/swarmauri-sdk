from swarmauri_evaluator_grammaticality import GrammaticalityEvaluator

provider = GrammaticalityEvaluator()
print(provider.evaluate("Mina send maps.", actor="Mina", verb="send"))
