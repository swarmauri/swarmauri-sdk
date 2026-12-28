from swarmauri_searchstrategy_bounded import BoundedSearchStrategy

print(list(BoundedSearchStrategy(limit=2).propose(range(10))))
