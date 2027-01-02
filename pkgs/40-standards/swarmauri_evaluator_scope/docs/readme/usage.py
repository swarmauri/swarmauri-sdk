from swarmauri_evaluator_scope import ScopeEvaluator

provider = ScopeEvaluator()
print(
    provider.evaluate(
        "One free change per order", item="ticket", benefit="change"
    )
)
