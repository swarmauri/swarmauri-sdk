from swarmauri_searchstrategy_grammar import GrammarSearchStrategy

print(
    len(list(GrammarSearchStrategy().propose({"x": [1, 2], "y": ["a", "b"]})))
)
