from swarmauri_searchstrategy_modelguided import ModelGuidedSearchStrategy

print(
    list(
        ModelGuidedSearchStrategy(limit=2).propose(
            "task", generate=lambda _: [1, 2, 3], allowed=lambda n: n % 2 == 0
        )
    )
)
