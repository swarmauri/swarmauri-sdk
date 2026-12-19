from swarmauri_evolutionstrategy_costaware import CostAwareEvolutionStrategy

p = CostAwareEvolutionStrategy()
rows = {"A": {"x": False}, "B": {"x": True}}
print(
    p.evolve(
        "A",
        rows["A"],
        rows.get,
        limit=2,
        candidates=["B"],
        check_seconds=2,
        wave_seconds=1,
    )["selected"]
)
