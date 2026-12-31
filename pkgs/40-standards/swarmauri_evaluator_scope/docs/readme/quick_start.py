from swarmauri_evaluator_scope import ScopeEvaluator

provider = ScopeEvaluator()
print(
    provider.evaluate(
        "One free change per ticket", item="ticket", benefit="change"
    )
)
