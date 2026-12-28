from swarmauri_searchstrategy_modelguided import ModelGuidedSearchStrategy

print(
    list(
        ModelGuidedSearchStrategy(limit=3).propose(
            2, generate=lambda n: [n, n], allowed=bool
        )
    )
)
