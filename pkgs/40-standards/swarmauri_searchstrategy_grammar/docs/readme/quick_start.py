from swarmauri_searchstrategy_grammar import GrammarSearchStrategy

print(
    list(
        GrammarSearchStrategy().propose(
            {"x": [1, 2]}, allowed=lambda r: r["x"] > 1
        )
    )
)
