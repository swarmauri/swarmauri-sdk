from swarmauri_evaluator_attribution import AttributionEvaluator

provider = AttributionEvaluator()
print(provider.evaluate('Lee said "ready"', speaker="May", quote="ready"))
