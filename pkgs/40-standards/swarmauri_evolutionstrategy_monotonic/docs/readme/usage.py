from swarmauri_evolutionstrategy_monotonic import MonotonicEvolutionStrategy

p = MonotonicEvolutionStrategy()
rows = {"A": {"x": False}, "B": {"x": True}}
print(
    p.evolve("A", rows["A"], rows.get, limit=2, candidates=["A"])["selected"]
)
