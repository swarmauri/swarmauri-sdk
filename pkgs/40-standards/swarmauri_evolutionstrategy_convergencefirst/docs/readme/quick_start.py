from swarmauri_evolutionstrategy_convergencefirst import (
    ConvergenceFirstEvolutionStrategy,
)

p = ConvergenceFirstEvolutionStrategy()
rows = {"A": {"x": False}, "B": {"x": True}}
print(
    p.evolve(
        "A",
        rows["A"],
        rows.get,
        limit=2,
        history=[rows["B"]],
        propose=lambda _, r: ["B"] if r["route"] == "reconcile" else [],
    )["selected"]
)
